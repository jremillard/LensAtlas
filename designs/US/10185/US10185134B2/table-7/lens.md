# Relay lens from a spherical image to a flat sensor, 0.87x

- lens: US10185134B2/table-7
- source: US10185134B2
- example: Table 7 in text.md
- type: relay lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- wavelength_um: 0.5876
- reading: AI

## Description

Small relay lens that stands behind a wide ball lens (table 5), together with six others at other
angles, and images its part of the spherical image onto a flat sensor. By The Regents of the
University of California, from the patent "Total internal reflection aperture stop imaging".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 1.15 from surface 1.
- Stop: surface 6.
- Aperture: not given in the text.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4.426 | 15 | 1.883 / 40.94 | LASFN17, element 1 |
| 2 | -7.763 | 0.75 | air |  |
| 3 | -3.999 | 4.5 | 1.5231 / 50.92 | KF5, element 2 |
| 4 | 12.498 | 1.939 | 1.816 / 46.62 | S-LAH59, element 3 |
| 5 | -17.146 | 2 | air |  |
| 6 | infinity | 2 | air | stop |
| 7 | 5.702 | 1.939 | 1.6324 / 63.78 | LAFK60, element 4 |
| 8 | -3.508 | 4.5 | 1.6727 / 32.21 | SF5, element 5 |
| 9 | 3.999 | 0.75 | air |  |
| 10 | 12.907 | 5.589 | 2.0222 / 29.06 | LASF35, element 6 |
| 11 | -12.72 | 1 | air |  |
| 12 | 9.999 | 1.5 | 2.1029 / 18.05 | L-BBH2, element 7 |
| 13 | 14.723 | 4 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| image | paraxial image from the last surface | object 1.15 in front of surface 1 | 4 | mm | 0.05 | printed | Table 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the index 1.8229 for LASFN17 (surface 1). The catalog index of K-LASFN17 is
  1.88300. With it the image lies at 4.024 (printed 4.000), with 1.8229 at 4.230. The same slip is
  in table 3. So 1.883 is used here.
- The object is the image sphere of table 5 (radius -5.899, hollow side towards the ball lens), 1.15
  in front of surface 1.
- The table was read by an AI from the text of the patent and traced before it was taken.
