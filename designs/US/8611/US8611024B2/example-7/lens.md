# Fisheye lens, 4 elements, 0.823 mm, f/2.9

- lens: US8611024B2/example-7
- source: US8611024B2
- example: Example 7, in text.md
- type: fisheye lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.823
- f_number: 2.9
- half_field_deg: 100.5
- wavelength_um: 0.54607
- reading: AI

## Description

A fisheye lens by Fujifilm for cars and security cameras. It has 4 elements; three are plastic with
aspheric surfaces. It sees more than a half sphere: 201 degrees in all.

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
- Half field: 100.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 18.4473 | 1.1 | 1.77620 / 49.6 | element 1 |
| 2 | 3.9615 | 1.8653 | air |  |
| 3 | -1.2096 | 1.1 | 1.53340 / 55.4 | element 2, asphere |
| 4 | -1.7525 | 0.4439 | air | asphere |
| 5 | -12.3671 | 2.1031 | 1.61965 / 25.5 | element 3, asphere |
| 6 | -10.7252 | 0.5257 | air | asphere |
| 7 | infinity | 0.05 | air | stop |
| 8 | 5.0035 | 1.3193 | 1.53340 / 55.4 | element 4, asphere |
| 9 | -1.0331 | 1.769 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 | A17 | A18 | A19 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 3 | -1 | 3.32027E-01 | -6.9619E-02 | 1.75275E-03 | -8.14096E-04 | -3.99266E-04 | 2.62738E-04 | -1.04083E-05 | 4.39013E-07 | 1.48539E-06 | -5.80385E-07 | -1.11525E-07 | -3.11264E-08 | -5.36088E-10 | 6.19375E-09 | 2.56661E-09 | -5.68227E-11 | -5.37297E-10 | 8.84899E-11 |
| 4 | -1 | 7.75963E-01 | -2.16125E-01 | 1.65536E-01 | 5.05057E-02 | -1.09776E-02 | -6.61244E-02 | -1.958E-02 | 2.32084E-02 | -9.70726E-06 | 1.67504E-04 | -1.17825E-04 | -1.22839E-04 | -9.95548E-05 | -5.95826E-05 | -5.88284E-06 | 1.59735E-05 | 1.75314E-05 | -5.70999E-06 |
| 5 | -1 | 4.24749E-01 | 1.1005E-01 | -4.07638E-01 | 1.59458E-01 | 1.02911E-01 | -2.16118E-02 | -4.21726E-02 | 2.67108E-03 | 6.98253E-03 | 3.50574E-03 | 3.39266E-05 | -9.76987E-04 | -7.24161E-04 | -1.72384E-04 | 7.76195E-05 | 1.22487E-04 | 5.74794E-05 | -3.76576E-05 |
| 6 | -1 | 2.70016E-02 | 1.65996E-01 | -2.91603E-01 | 2.19788E-01 | 1.40183E-01 | 1.12653E-03 | -2.9776E-01 | -1.71171E-01 | 3.40228E-01 | 3.62878E-01 | -4.26406E-01 | -1.53022E-01 | 3.71372E-01 | -1.72999E-01 | -1.15243E-01 | 7.92883E-02 | 7.45992E-02 | -4.4522E-02 |
| 8 | -1 | -3.45442E-01 | 3.41899E+00 | -1.41671E+01 | 1.49568E+01 | 3.57605E+01 | 2.91458E+01 | -4.97629E+02 | 3.38004E+02 | 1.23849E+03 | -1.23741E+02 | -1.44797E+03 | -4.26434E+03 | -2.44421E+03 | 3.97231E+03 | 4.90443E+04 | -1.02677E+04 | -1.61194E+05 | 1.36354E+05 |
| 9 | -1 | 5.50143E-02 | -2.09418E-01 | 3.5509E-01 | -5.72578E-02 | -4.39958E-02 | -4.13295E-01 | 2.48471E-01 | 2.1574E-01 | 4.90114E-02 | -3.86469E-02 | -7.87345E-02 | -7.12486E-02 | -3.73169E-02 | -3.19576E-03 | 2.50949E-02 | 5.25043E-02 | 2.09098E-02 | -3.07445E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.823 | mm | 0.00329 | printed | table 17 |
| bf | paraxial image distance from the last surface |  | 1.769 | mm | 0.00708 | printed | table 17, with the cover glass left out (its length in air) |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints 1 + K (KA) = 0 for all aspheric surfaces. The table has K = -1.
- The table was read by an AI from the text of the patent and traced before it was taken.
