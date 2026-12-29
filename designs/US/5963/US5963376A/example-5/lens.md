# Zoom lens with a free-form prism, 7.5x, f = 7 to 49 mm

- lens: US5963376A/example-5
- source: US5963376A
- example: example 5, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, freeform XY polynomial, mirror, tilted and decentered
- materials: model glass
- configurations: 3
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens for a video or digital camera, by Olympus. Three ordinary groups in front move for
zooming. The fourth group is a glass prism with free-form faces that stands still: it folds the
light twice, so the camera can be flat, and its faces focus at the same time.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z.
- After a mirror the light runs the other way. The material after a mirror is the one before it.
- Index and Abbe number are at the d line (587.6 nm).
- XY polynomial: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of C x^m y^n, with r² = x² + y².
- A coordinate break moves and turns the axes for everything after it: first by the decenters, then
  about x, then about the new y, then about the new z ("tilts first": the reverse). A positive tilt
  about x turns the z axis towards -y, a positive tilt about y turns it towards +x. Its thickness
  follows the new z axis.

## System

- Object at infinity.
- Stop: surface 11.
- Aperture: see the table.
- Half field: see the table.
- Wavelengths: 0.5876 um. The main one is 0.5876 um.
- Image: surface 25, plane.

| position | entrance pupil diameter | half field (deg) | d5 | d10 | d11 | d13 |
|---|---|---|---|---|---|---|
| 1 | 3.6 | 21.2 | 1.00933 | 14.09495 | 3.7508 | 11.55768 |
| 2 | 7.5 | 9.4 | 9.0844 | 6.01987 | 13.30848 | 2 |
| 3 | 22.7 | 2.8 | 14.06432 | 1.03995 | 1 | 14.30848 |

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 40.073 | 1.5 | 1.8467 / 23.78 | surface 1 in the patent |
| 2 | sphere | 20.827 | 6 | 1.5687 / 63.16 | surface 2 in the patent |
| 3 | sphere | -55.729 | 0.15 | air | surface 3 in the patent |
| 4 | sphere | 22.484 | 5 | 1.6031 / 60.7 | surface 4 in the patent |
| 5 | sphere | 50.455 | d5 | air | surface 5 in the patent |
| 6 | sphere | -29.503 | 1.1 | 1.6031 / 60.7 | surface 6 in the patent |
| 7 | sphere | 11.274 | 2.63 | air | surface 7 in the patent |
| 8 | sphere | -24.876 | 1 | 1.6031 / 60.7 | surface 8 in the patent |
| 9 | sphere | 5.056 | 2.16 | 1.8052 / 25.43 | surface 9 in the patent |
| 10 | sphere | 9.24 | d10 | air | surface 10 in the patent |
| 11 | sphere | infinity | d11 | air | surface 11 in the patent, stop |
| 12 | sphere | -42.331 | 3 | 1.5638 / 60.7 | surface 12 in the patent |
| 13 | sphere | -24.437 | d13 | air | surface 13 in the patent |
| 14 | XY polynomial | infinity | 32 | 1.5163 / 64.15 | surface 14 in the patent |
| 15 | coordinate break |  | 0 |  |  |
| 16 | XY polynomial | infinity | 0 | mirror | surface 15 in the patent |
| 17 | coordinate break |  | -17.67766953 |  |  |
| 18 | coordinate break |  | 0 |  |  |
| 19 | XY polynomial | infinity | 0 | mirror | surface 16 in the patent |
| 20 | coordinate break |  | 0 |  |  |
| 21 | coordinate break |  | 0 |  |  |
| 22 | XY polynomial | infinity | 0 | air | surface 17 in the patent |
| 23 | coordinate break |  | 0 |  |  |
| 24 | coordinate break |  | 0 |  |  |
| 25 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 14 | surface 16 | surface 19 | surface 22 |
|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 |
| x^2 y^0 | -1.454E-02 | -4.8224E-03 | 4.1781E-03 | 3.0958E-03 |
| x^0 y^2 | -1.9224E-02 | -3.692E-03 | 4.6626E-03 | 2.3157E-02 |
| x^2 y^1 | 1.1054E-04 | 2.0576E-05 | -5.1888E-06 | -4.1327E-05 |
| x^0 y^3 | -2.2302E-04 | -4.832E-06 | -3.0097E-05 | 2.5238E-04 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 15 | 0 | 0 | 22.5 | 0 | 0 | decenter first |
| 17 | 0 | 0 | -22.5 | 0 | 0 | tilts first |
| 18 | 0 | 17.67766953 | 67.5 | 0 | 0 | decenter first |
| 20 | 0 | -17.67766953 | -67.5 | 0 | 0 | tilts first |
| 21 | 0 | -14.32233047 | 90 | 0 | 0 | decenter first |
| 23 | 0 | 14.32233047 | -90 | 0 | 0 | tilts first |
| 24 | 0 | -24.32233047 | 90.66 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| fx_1 | focal length in x | position 1 | 6.575054 | mm | 0.08265692 | printed | Example 5, Fx, in text.md |
| fx_2 | focal length in x | position 2 | 15.218384 | mm | 0.06087354 | printed | Example 5, Fx, in text.md |
| fx_3 | focal length in x | position 3 | 49.091802 | mm | 0.19636721 | printed | Example 5, Fx, in text.md |
| fy_1 | focal length in y | position 1 | 6.538939 | mm | 0.04610219 | printed | Example 5, Fy, in text.md |
| fy_2 | focal length in y | position 2 | 15.076134 | mm | 0.06030454 | printed | Example 5, Fy, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- **Doubtful value:** Fy in position 3 is printed as 43.2526, calculated 48.43. It is left out of
  the expected results. The other five agree within 1.1 %.
- The middle position has no printed pupil and field. The pupil is interpolated with the focal
  length, the half field is calculated from the picture width.
- The half field in the table is the one across (x). In y it is 16.2 to 2.1 degrees.
- Focal lengths in x and y are measured with rays very close to the axis: distance of the ray from
  the axis in front of the lens, divided by the change of its angle behind the lens.
- In the prism the patent gives distances and tilts along the folded axis. The absolute places are
  worked out from them. Each surface of the prism stands between two coordinate breaks, and the
  second one undoes the first. A thickness is the step in Z to the next surface and is negative
  where the light turns back.
- A positive tilt of the patent turns the z axis towards +y; the sign is reversed here.
- The coefficients of the patent are numbered in another way than in later patents of this maker:
  C_5 y^2, C_7 x^2, C_8 y^3, C_10 x^2 y. The ray trace confirms this.
- The table was read by an AI from the text of the patent and traced with a 3D ray tracer of its own
  before it was taken.
