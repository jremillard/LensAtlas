# Zoom lens with a free-form prism, 5.3x, f = 10 to 51 mm

- lens: US5963376A/example-7
- source: US5963376A
- example: example 7, in text.md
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
- Image: surface 28, plane.

| position | entrance pupil diameter | half field (deg) | d5 | d10 | d11 | d13 |
|---|---|---|---|---|---|---|
| 1 | 7.1 | 14.7 | 1.08861 | 13.60679 | 1 | 8.39621 |
| 2 | 8.2 | 7.7 | 8.99025 | 5.70515 | 6.63507 | 2.76113 |
| 3 | 12.2 | 2.8 | 13.15755 | 1.53785 | 1 | 8.39621 |

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 63.679 | 1.5 | 1.8467 / 23.78 | surface 1 in the patent |
| 2 | sphere | 29.117 | 6 | 1.5687 / 63.16 | surface 2 in the patent |
| 3 | sphere | -54.462 | 0.15 | air | surface 3 in the patent |
| 4 | sphere | 15.586 | 5 | 1.6031 / 60.7 | surface 4 in the patent |
| 5 | sphere | 25.619 | d5 | air | surface 5 in the patent |
| 6 | sphere | -45.507 | 1.1 | 1.6031 / 60.7 | surface 6 in the patent |
| 7 | sphere | 13.417 | 2.63 | air | surface 7 in the patent |
| 8 | sphere | -11.406 | 1 | 1.6031 / 60.7 | surface 8 in the patent |
| 9 | sphere | 7.538 | 2.16 | 1.8052 / 25.43 | surface 9 in the patent |
| 10 | sphere | 16.174 | d10 | air | surface 10 in the patent |
| 11 | sphere | infinity | d11 | air | surface 11 in the patent, stop |
| 12 | sphere | 31.5 | 3 | 1.5638 / 60.7 | surface 12 in the patent |
| 13 | sphere | -19.687 | d13 | air | surface 13 in the patent |
| 14 | sphere | infinity | -0.088 | air | surface 14 in the patent |
| 15 | coordinate break |  | 0 |  |  |
| 16 | XY polynomial | infinity | 0 | 1.5163 / 64.15 | surface 15 in the patent |
| 17 | coordinate break |  | 9.222 |  |  |
| 18 | coordinate break |  | 0 |  |  |
| 19 | XY polynomial | infinity | 0 | mirror | surface 16 in the patent |
| 20 | coordinate break |  | 3.15 |  |  |
| 21 | coordinate break |  | 0 |  |  |
| 22 | XY polynomial | infinity | 0 | mirror | surface 17 in the patent |
| 23 | coordinate break |  | -3.15 |  |  |
| 24 | coordinate break |  | 0 |  |  |
| 25 | XY polynomial | infinity | 0 | air | surface 18 in the patent |
| 26 | coordinate break |  | 7.739 |  |  |
| 27 | coordinate break |  | 0 |  |  |
| 28 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 16 | surface 19 | surface 22 | surface 25 |
|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 |
| x^2 y^0 | 4.5829E-02 | -6.1247E-04 | -2.1835E-03 | -6.1247E-04 |
| x^0 y^2 | 4.2276E-02 | 1.7567E-03 | 9.9191E-03 | 1.7567E-03 |
| x^2 y^1 | 9.0513E-05 | 1.1332E-04 | 4.3088E-04 | 1.1332E-04 |
| x^0 y^3 | 2.7185E-04 | 6.5561E-06 | -1.222E-04 | 6.5561E-06 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 15 | 0 | 0 | -8.11 | 0 | 0 | decenter first |
| 17 | 0 | 0 | 8.11 | 0 | 0 | tilts first |
| 18 | 0 | 0.447 | -58.11 | 0 | 0 | decenter first |
| 20 | 0 | -0.447 | 58.11 | 0 | 0 | tilts first |
| 21 | 0 | -6.813 | -84.02 | 0 | 0 | decenter first |
| 23 | 0 | 6.813 | 84.02 | 0 | 0 | tilts first |
| 24 | 0 | 0.447 | -58.11 | 0 | 0 | decenter first |
| 26 | 0 | -0.447 | 58.11 | 0 | 0 | tilts first |
| 27 | 0 | -0.598 | -52.06 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| fx_1 | focal length in x | position 1 | 9.637625 | mm | 0.0385505 | printed | Example 7, Fx, in text.md |
| fx_2 | focal length in x | position 2 | 18.618507 | mm | 0.07447403 | printed | Example 7, Fx, in text.md |
| fx_3 | focal length in x | position 3 | 50.761421 | mm | 0.20304568 | printed | Example 7, Fx, in text.md |
| fy_1 | focal length in y | position 1 | 7.199424 | mm | 0.09100802 | printed | Example 7, Fy, in text.md |
| fy_2 | focal length in y | position 2 | 14.144272 | mm | 0.065579 | printed | Example 7, Fy, in text.md |
| fy_3 | focal length in y | position 3 | 38.197097 | mm | 0.15278839 | printed | Example 7, Fy, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text gives the field angles of Examples 5 and 6 (21.2 to 2.8 degrees), which do not fit the
  longer focal length at the wide end. The half field in the table is calculated from the printed
  half width of the picture, 2.52 mm.
- The entrance pupil of the middle position is interpolated with the focal length.
- The half field in the table is the one across (x).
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
