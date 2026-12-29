# Zoom lens with a free-form prism, 6.3x, f = 8 to 48 mm

- lens: US5963376A/example-6
- source: US5963376A
- example: example 6, in text.md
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
- Stop: surface 13.
- Aperture: see the table.
- Half field: see the table.
- Wavelengths: 0.5876 um. The main one is 0.5876 um.
- Image: surface 24, plane.

| position | entrance pupil diameter | half field (deg) | d5 | d10 | d12 |
|---|---|---|---|---|---|
| 1 | 3.6 | 21.2 | 1.2784 | 18.82863 | 5.30572 |
| 2 | 8 | 8.5 | 8.66092 | 15.75184 | 1 |
| 3 | 22.7 | 2.8 | 13.02166 | 1 | 11.3911 |

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 52.745 | 1.5 | 1.8467 / 23.78 | surface 1 in the patent |
| 2 | sphere | 27.171 | 6 | 1.5687 / 63.16 | surface 2 in the patent |
| 3 | sphere | -63.969 | 0.15 | air | surface 3 in the patent |
| 4 | sphere | 18.289 | 5 | 1.6031 / 60.7 | surface 4 in the patent |
| 5 | sphere | 41.065 | d5 | air | surface 5 in the patent |
| 6 | sphere | -47.5 | 1.1 | 1.6031 / 60.7 | surface 6 in the patent |
| 7 | sphere | 9.408 | 2.63 | air | surface 7 in the patent |
| 8 | sphere | -28.044 | 1 | 1.6031 / 60.7 | surface 8 in the patent |
| 9 | sphere | 6.637 | 2.16 | 1.8052 / 25.43 | surface 9 in the patent |
| 10 | sphere | 12.544 | d10 | air | surface 10 in the patent |
| 11 | sphere | -23.365 | 3 | 1.5638 / 60.7 | surface 11 in the patent |
| 12 | sphere | -13.718 | d12 | air | surface 12 in the patent |
| 13 | XY polynomial | infinity | 14 | 1.5163 / 64.15 | surface 13 in the patent, stop |
| 14 | coordinate break |  | 0 |  |  |
| 15 | XY polynomial | infinity | 0 | mirror | surface 14 in the patent |
| 16 | coordinate break |  | -7.77817459 |  |  |
| 17 | coordinate break |  | 0 |  |  |
| 18 | XY polynomial | infinity | 0 | mirror | surface 15 in the patent |
| 19 | coordinate break |  | 0 |  |  |
| 20 | coordinate break |  | 0 |  |  |
| 21 | XY polynomial | infinity | 0 | air | surface 16 in the patent |
| 22 | coordinate break |  | 0 |  |  |
| 23 | coordinate break |  | 0 |  |  |
| 24 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 13 | surface 15 | surface 18 | surface 21 |
|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 |
| x^2 y^0 | 4.8893E-03 | -6.6959E-03 | 4.183E-03 | 1.885E-02 |
| x^0 y^2 | -7.8476E-03 | -4.9754E-03 | 6.7139E-03 | -9.7952E-03 |
| x^2 y^1 | 1.0419E-03 | 8.8656E-05 | -1.1745E-04 | -4.062E-03 |
| x^0 y^3 | 1.9751E-04 | -4.4642E-05 | -1.5508E-04 | 5.357E-04 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 14 | 0 | 0 | 22.5 | 0 | 0 | decenter first |
| 16 | 0 | 0 | -22.5 | 0 | 0 | tilts first |
| 17 | 0 | 7.77817459 | 67.5 | 0 | 0 | decenter first |
| 19 | 0 | -7.77817459 | -67.5 | 0 | 0 | tilts first |
| 20 | 0 | -7.22182541 | 90 | 0 | 0 | decenter first |
| 22 | 0 | 7.22182541 | -90 | 0 | 0 | tilts first |
| 23 | 0 | -12.47682541 | 107.22 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| axis | y of the ray along the axis on the image | position 1 | 0 | mm | 0.02 | printed | image plane of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- **Doubtful values:** the printed focal lengths do not follow from the table. Printed: Fx 7.642
  (calculated 8.057); Fx 16.92 (calculated 17.74); Fx 48.22 (calculated 50.46); Fy 5.491 (calculated
  5.628); Fy 11.7 (calculated 12.4); Fy 32.87 (calculated 35.58). All the same the light on the axis
  meets on the printed image plane within 0.03 mm rms in all three positions. A wrong number in the
  table would show there, so the table is taken as right.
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
