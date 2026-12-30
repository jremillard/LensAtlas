# Fisheye lens, 4 elements, 0.83 mm, f/2.8

- lens: US8611024B2/example-4
- source: US8611024B2
- example: Example 4, in text.md
- type: fisheye lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.83
- f_number: 2.8
- half_field_deg: 104.5
- wavelength_um: 0.54607
- reading: AI

## Description

A fisheye lens by Fujifilm for cars and security cameras. It has 4 elements; three are plastic with
aspheric surfaces. It sees more than a half sphere: 209 degrees in all.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index at the e line (546.07 nm), Abbe number at the d line, as printed.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 104.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 13.8535 | 1.1 | 1.88814 / 49.6 | element 1 |
| 2 | 4.0511 | 2.1998 | air |  |
| 3 | -1.84 | 1.1 | 1.53340 / 55.4 | element 2, asphere |
| 4 | -4.6411 | 0.4439 | air | asphere |
| 5 | 6.3349 | 2.2439 | 1.61965 / 25.5 | element 3, asphere |
| 6 | -9.1102 | 0.445 | air | asphere |
| 7 | infinity | 0.2309 | air | stop |
| 8 | 34.3949 | 1.9356 | 1.53340 / 55.4 | element 4, asphere |
| 9 | -0.9002 | 1.665 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 | A17 | A18 | A19 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 3 | -1 | 2.47951E-01 | -7.39826E-02 | 6.74033E-03 | -1.31146E-03 | -2.55385E-04 | 2.68676E-04 | -8.90087E-06 | 3.50222E-06 | 1.17506E-06 | -9.74378E-07 | -1.27509E-07 | -3.1505E-08 | -2.50152E-09 | 6.61463E-09 | 2.20552E-09 | 4.96175E-12 | -5.13132E-10 | 9.13414E-11 |
| 4 | -1 | 7.93636E-01 | -2.25089E-01 | 6.22582E-02 | 9.03942E-02 | -3.67429E-02 | -5.58215E-02 | -3.92115E-02 | 2.48189E-02 | 8.94667E-03 | 3.4926E-04 | 7.76717E-04 | -3.08013E-04 | 3.93557E-06 | -2.66204E-05 | -4.77324E-04 | 2.76939E-05 | 1.27422E-04 | -2.40697E-05 |
| 5 | -1 | 3.91351E-01 | 3.40635E-02 | -3.07519E-01 | 2.10887E-01 | 1.91756E-02 | -1.73697E-02 | -3.68984E-02 | 6.55019E-03 | 3.35673E-03 | 3.34033E-03 | 8.46577E-04 | -8.62789E-04 | -8.89477E-04 | 7.4171E-06 | 5.95476E-05 | 1.27562E-04 | 7.58839E-05 | -5.81432E-05 |
| 6 | -1 | 2.21723E-02 | 1.12374E-01 | -1.84084E-01 | 1.34857E-01 | 1.15388E-01 | -9.97842E-02 | -2.68615E-01 | -4.13079E-02 | 2.28705E-01 | 4.36166E-01 | -4.07643E-01 | -1.63429E-01 | 3.44362E-01 | -2.1758E-01 | -1.07255E-01 | 1.1425E-01 | 8.58556E-02 | -5.9293E-02 |
| 8 | -1 | -3.01168E-01 | 2.65852E+00 | -1.19286E+01 | 1.48219E+01 | 2.38041E+01 | 3.83923E+01 | -4.91437E+02 | 6.69926E+02 | 4.42259E+02 | -2.02482E+03 | 4.68042E+03 | -4.43029E+03 | -1.02437E+04 | 1.95093E+04 | -5.79614E+03 | 1.8088E+04 | -4.61691E+04 | 2.6151E+04 |
| 9 | -1 | 1.6622E-01 | -6.04236E-01 | 8.61562E-01 | -3.98184E-01 | 2.66167E-02 | -2.05684E-01 | 8.95633E-02 | 1.60416E-01 | -8.60353E-02 | -4.13729E-03 | 4.4372E-02 | -6.61971E-02 | 9.04846E-03 | 2.42353E-02 | -1.34318E-02 | -5.20539E-04 | 6.5485E-03 | -2.7436E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.83 | mm | 0.00332 | printed | table 17 |
| bf | paraxial image distance from the last surface |  | 1.665 | mm | 0.00666 | printed | table 17, with the cover glass left out (its length in air) |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints 1 + K (KA) = 0 for all aspheric surfaces. The table has K = -1.
- The table was read by an AI from the text of the patent and traced before it was taken.
