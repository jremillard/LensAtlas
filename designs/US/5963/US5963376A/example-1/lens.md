# Zoom lens with a free-form prism, 6.4x, f = 8 to 51 mm

- lens: US5963376A/example-1
- source: US5963376A
- example: example 1, in text.md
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
- Image: surface 40, plane.

| position | entrance pupil diameter | half field (deg) | d5 | d10 | d11 | d13 |
|---|---|---|---|---|---|---|
| 1 | 3.6 | 17.4 | 1 | 14.10427 | 7.96317 | 7.19172 |
| 2 | 7.8 | 8.2 | 8.9842 | 6.12008 | 15.0549 | 0.1 |
| 3 | 22.7 | 2.8 | 14.10427 | 1 | 5.03092 | 10.12398 |

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 45.155 | 1.5 | 1.8467 / 23.78 | surface 1 in the patent |
| 2 | sphere | 21.06 | 6 | 1.5687 / 63.16 | surface 2 in the patent |
| 3 | sphere | -101.082 | 0.15 | air | surface 3 in the patent |
| 4 | sphere | 23.199 | 5 | 1.6031 / 60.7 | surface 4 in the patent |
| 5 | sphere | 182.642 | d5 | air | surface 5 in the patent |
| 6 | sphere | 26.546 | 1.1 | 1.6031 / 60.7 | surface 6 in the patent |
| 7 | sphere | 6.828 | 2.63 | air | surface 7 in the patent |
| 8 | sphere | -9.33 | 1 | 1.6031 / 60.7 | surface 8 in the patent |
| 9 | sphere | 6.947 | 2.16 | 1.8052 / 25.43 | surface 9 in the patent |
| 10 | sphere | 21.842 | d10 | air | surface 10 in the patent |
| 11 | sphere | infinity | d11 | air | surface 11 in the patent, stop |
| 12 | sphere | 205.034 | 3 | 1.5638 / 60.7 | surface 12 in the patent |
| 13 | sphere | -57.143 | d13 | air | surface 13 in the patent |
| 14 | sphere | infinity | 2.876 | air | surface 14 in the patent |
| 15 | coordinate break |  | 0 |  |  |
| 16 | XY polynomial | infinity | 0 | 1.5163 / 64.15 | surface 15 in the patent |
| 17 | coordinate break |  | 9.452 |  |  |
| 18 | coordinate break |  | 0 |  |  |
| 19 | XY polynomial | infinity | 0 | mirror | surface 16 in the patent |
| 20 | coordinate break |  | -9.452 |  |  |
| 21 | coordinate break |  | 0 |  |  |
| 22 | XY polynomial | infinity | 0 | mirror | surface 17 in the patent |
| 23 | coordinate break |  | 4.342 |  |  |
| 24 | coordinate break |  | 0 |  |  |
| 25 | XY polynomial | infinity | 0 | air | surface 18 in the patent |
| 26 | coordinate break |  | 0.067 |  |  |
| 27 | coordinate break |  | 0 |  |  |
| 28 | sphere | infinity | 0 | 1.5477 / 62.84 | surface 19 in the patent, filter |
| 29 | coordinate break |  | 2.12739758 |  |  |
| 30 | coordinate break |  | 0 |  |  |
| 31 | sphere | infinity | 0 | air | surface 20 in the patent |
| 32 | coordinate break |  | 1.13855905 |  |  |
| 33 | coordinate break |  | 0 |  |  |
| 34 | sphere | infinity | 0 | 1.4875 / 70.21 | surface 21 in the patent, cover glass |
| 35 | coordinate break |  | 0.56927952 |  |  |
| 36 | coordinate break |  | 0 |  |  |
| 37 | sphere | infinity | 0 | air | surface 22 in the patent |
| 38 | coordinate break |  | 0.39849567 |  |  |
| 39 | coordinate break |  | 0 |  |  |
| 40 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 16 | surface 19 | surface 22 | surface 25 |
|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 |
| x^2 y^0 | -4.7301E-05 | -1.0291E-02 | -4.7301E-05 | 3.757E-02 |
| x^0 y^2 | 1.0473E-03 | -7.2581E-03 | 1.0473E-03 | 6.1245E-03 |
| x^2 y^1 | 1.6149E-04 | 5.2271E-05 | 1.6149E-04 | -3.2308E-03 |
| x^0 y^3 | 1.7824E-04 | 1.5904E-04 | 1.7824E-04 | 1.8959E-03 |
| x^4 y^0 | 1.9727E-06 |  | 1.9727E-06 | 4.9686E-05 |
| x^2 y^2 | 5.4551E-06 |  | 5.4551E-06 | 2.9753E-04 |
| x^0 y^4 | 3.8841E-06 |  | 3.8841E-06 | -5.8327E-05 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 15 | 0 | 5.013 | -24.37 | 0 | 0 | decenter first |
| 17 | 0 | -5.013 | 24.37 | 0 | 0 | tilts first |
| 18 | 0 | 1.077 | 7.04 | 0 | 0 | decenter first |
| 20 | 0 | -1.077 | -7.04 | 0 | 0 | tilts first |
| 21 | 0 | 5.013 | -24.37 | 0 | 0 | decenter first |
| 23 | 0 | -5.013 | 24.37 | 0 | 0 | tilts first |
| 24 | 0 | 17.881 | -97.82 | 0 | 0 | decenter first |
| 26 | 0 | -17.881 | 97.82 | 0 | 0 | tilts first |
| 27 | 0 | 17.978 | -55.3 | 0 | 0 | decenter first |
| 29 | 0 | -17.978 | 55.3 | 0 | 0 | tilts first |
| 30 | 0 | 21.05035228 | -55.3 | 0 | 0 | decenter first |
| 32 | 0 | -21.05035228 | 55.3 | 0 | 0 | tilts first |
| 33 | 0 | 22.69464036 | -55.3 | 0 | 0 | decenter first |
| 35 | 0 | -22.69464036 | 55.3 | 0 | 0 | tilts first |
| 36 | 0 | 23.5167844 | -55.3 | 0 | 0 | decenter first |
| 38 | 0 | -23.5167844 | 55.3 | 0 | 0 | tilts first |
| 39 | 0 | 24.09228523 | -55.3 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| fx_1 | focal length in x | position 1 | 8.061266 | mm | 0.0354278 | printed | Example 1, Fx, in text.md |
| fx_2 | focal length in x | position 2 | 17.568517 | mm | 0.07027407 | printed | Example 1, Fx, in text.md |
| fx_3 | focal length in x | position 3 | 51.413882 | mm | 0.20565553 | printed | Example 1, Fx, in text.md |
| fy_1 | focal length in y | position 1 | 6.046315 | mm | 0.05983034 | printed | Example 1, Fy, in text.md |
| fy_2 | focal length in y | position 2 | 13.075314 | mm | 0.06864103 | printed | Example 1, Fy, in text.md |
| fy_3 | focal length in y | position 3 | 38.197097 | mm | 0.15278839 | printed | Example 1, Fy, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The printed image plane is not in the focus: the rays near the axis meet 0.9 to 1.0 mm (in x) and
  0.6 mm (in y) behind it, by the same amount in all three positions, while the focal lengths agree.
  So one distance behind the prism seems to be too short, or a plate is missing. Nothing in the text
  shows which one, and the values are kept as printed. For a sharp picture move the image by 0.8 mm.
- The text gives field angles of 27.2 to 14.4 degrees and entrance pupils of 7.1 to 12.2 mm. These
  are the numbers of Example 2, which is a lens of 42 to 71 mm, and cannot belong to this lens. The
  half field in the table is calculated from the printed half width of the picture, 2.52 mm. For the
  entrance pupil the values of Examples 5 to 7, with the same picture size, are used; they are an
  assumption.
- The entrance pupil of the middle position is interpolated with the focal length.
- The half field in the table is the one across (x).
- Focal lengths in x and y are measured with rays very close to the axis: distance of the ray from
  the axis in front of the lens, divided by the change of its angle behind the lens.
- Behind the front groups the patent gives the places (Y, Z) and tilts from a reference plane. Each
  surface of the prism stands between two coordinate breaks, and the second one undoes the first. A
  thickness is the step in Z to the next surface and is negative where the light turns back.
- A positive tilt of the patent turns the z axis towards +y; the sign is reversed here.
- The coefficients of the patent are numbered in another way than in later patents of this maker:
  C_5 y^2, C_7 x^2, C_8 y^3, C_10 x^2 y, C_12 y^4, C_14 x^2 y^2, C_16 x^4. The ray trace confirms
  this.
- One face of the prism is used twice, once to let the light through and once as a mirror. It has a
  row for each pass.
- The table was read by an AI from the text of the patent and traced with a 3D ray tracer of its own
  before it was taken.
