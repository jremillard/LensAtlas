# Zoom lens with a free-form prism, 1.7x, f = 42 to 71 mm, front groups as thin lenses

- lens: US5963376A/example-2
- source: US5963376A
- example: example 2, in text.md
- type: zoom lens
- elements: 4
- surfaces: sphere, freeform XY polynomial, mirror, tilted and decentered
- materials: model glass
- configurations: 3
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens for a small-film camera, by Olympus. Three groups in front move for zooming. The fourth
group is a glass prism with free-form faces that stands still: it folds the light twice, so the
camera can be flat, and its faces focus at the same time.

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
- Stop: surface 7.
- Aperture: see the table.
- Half field: see the table.
- Wavelengths: 0.5876 um. The main one is 0.5876 um.
- Image: surface 21, plane.

| position | entrance pupil diameter | half field (deg) | d2 | d4 | d6 |
|---|---|---|---|---|---|
| 1 | 7 | 27.2 | 1 | 1 | 48 |
| 2 | 9.8 | 18.5 | 21.49207 | 1 | 27.50793 |
| 3 | 14 | 14.4 | 1 | 48 | 1 |

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 18092.32 | 0 | 100 | surface 1 in the patent, group 1, thin lens |
| 2 | sphere | infinity | d2 | air | surface 2 in the patent |
| 3 | sphere | -160191.809 | 0 | 100 | surface 3 in the patent, group 2, thin lens |
| 4 | sphere | infinity | d4 | air | surface 4 in the patent |
| 5 | sphere | -8687.641 | 0 | 100 | surface 5 in the patent, group 3, thin lens |
| 6 | sphere | infinity | d6 | air | surface 6 in the patent |
| 7 | sphere | infinity | 29.752 | air | surface 7 in the patent, stop |
| 8 | coordinate break |  | 0 |  |  |
| 9 | XY polynomial | infinity | 0 | 1.5163 / 64.15 | surface 8 in the patent |
| 10 | coordinate break |  | 25.726 |  |  |
| 11 | coordinate break |  | 0 |  |  |
| 12 | XY polynomial | infinity | 0 | mirror | surface 9 in the patent |
| 13 | coordinate break |  | -25.726 |  |  |
| 14 | coordinate break |  | 0 |  |  |
| 15 | XY polynomial | infinity | 0 | mirror | surface 10 in the patent |
| 16 | coordinate break |  | 15.476 |  |  |
| 17 | coordinate break |  | 0 |  |  |
| 18 | XY polynomial | infinity | 0 | air | surface 11 in the patent |
| 19 | coordinate break |  | 23.83 |  |  |
| 20 | coordinate break |  | 0 |  |  |
| 21 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 9 | surface 12 | surface 15 | surface 18 |
|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 |
| x^2 y^0 | -2.3618E-03 | -4.0218E-03 | -2.3618E-03 | -7.1551E-03 |
| x^0 y^2 | 2.5758E-04 | -2.5242E-03 | 2.5758E-04 | 9.2664E-04 |
| x^2 y^1 | 2.125E-05 | -1.0881E-06 | 2.125E-05 | 3.086E-05 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 8 | 0 | -21.891 | 5.63 | 0 | 0 | decenter first |
| 10 | 0 | 21.891 | -5.63 | 0 | 0 | tilts first |
| 11 | 0 | -0.877 | -18.55 | 0 | 0 | decenter first |
| 13 | 0 | 0.877 | 18.55 | 0 | 0 | tilts first |
| 14 | 0 | -21.891 | 5.63 | 0 | 0 | decenter first |
| 16 | 0 | 21.891 | -5.63 | 0 | 0 | tilts first |
| 17 | 0 | -40.666 | 68.34 | 0 | 0 | decenter first |
| 19 | 0 | 40.666 | -68.34 | 0 | 0 | tilts first |
| 20 | 0 | -61.138 | 44.15 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| fx_1 | focal length in x | position 1 | 42.052145 | mm | 0.16820858 | printed | Example 2, Fx, in text.md |
| fx_2 | focal length in x | position 2 | 53.676865 | mm | 0.21470746 | printed | Example 2, Fx, in text.md |
| fx_3 | focal length in x | position 3 | 71.326676 | mm | 0.2853067 | printed | Example 2, Fx, in text.md |
| fy_1 | focal length in y | position 1 | 42.480884 | mm | 0.16992354 | printed | Example 2, Fy, in text.md |
| fy_2 | focal length in y | position 2 | 54.200542 | mm | 0.21680217 | printed | Example 2, Fy, in text.md |
| fy_3 | focal length in y | position 3 | 72.04611 | mm | 0.28818444 | printed | Example 2, Fy, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The middle position has no printed pupil and field. The pupil is interpolated with the focal
  length, the half field is calculated from the picture width.
- The half field in the table is the one across (x). In y it is 18.9 to 9.7 degrees.
- The three moving groups are written the way of the patent: as thin lenses with the index 100 and
  no color error. They stand for groups that were still to be designed.
- Focal lengths in x and y are measured with rays very close to the axis: distance of the ray from
  the axis in front of the lens, divided by the change of its angle behind the lens.
- Behind the front groups the patent gives the places (Y, Z) and tilts from a reference plane. Each
  surface of the prism stands between two coordinate breaks, and the second one undoes the first. A
  thickness is the step in Z to the next surface and is negative where the light turns back.
- A positive tilt of the patent turns the z axis towards +y; the sign is reversed here.
- The coefficients of the patent are numbered in another way than in later patents of this maker:
  C_5 y^2, C_7 x^2, C_8 y^3, C_10 x^2 y. The ray trace confirms this.
- One face of the prism is used twice, once to let the light through and once as a mirror. It has a
  row for each pass.
- The table was read by an AI from the text of the patent and traced with a 3D ray tracer of its own
  before it was taken.
