# Fisheye lens, 4 elements, 0.878 mm, f/2.8

- lens: US8611024B2/example-3
- source: US8611024B2
- example: Example 3, in text.md
- type: fisheye lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.878
- f_number: 2.8
- half_field_deg: 105.7
- wavelength_um: 0.54607
- reading: AI

## Description

A fisheye lens by Fujifilm for cars and security cameras. It has 4 elements; three are plastic with
aspheric surfaces. It sees more than a half sphere: 211.4 degrees in all.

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
- Half field: 105.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14.607 | 1.1 | 1.77620 / 49.6 | element 1 |
| 2 | 3.959 | 2.0921 | air |  |
| 3 | -1.8773 | 1.1 | 1.53340 / 55.4 | element 2, asphere |
| 4 | -140.0089 | 0.4439 | air | asphere |
| 5 | 5.733 | 2.0716 | 1.61965 / 25.5 | element 3, asphere |
| 6 | -16.5798 | 0.534 | air | asphere |
| 7 | infinity | 0.231 | air | stop |
| 8 | 110.9665 | 1.5594 | 1.53340 / 55.4 | element 4, asphere |
| 9 | -1.0191 | 2.24 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 | A17 | A18 | A19 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 3 | -1 | 2.85671E-01 | -8.53337E-02 | 2.78549E-03 | -7.69191E-04 | -2.06187E-03 | 1.38402E-03 | 4.35651E-05 | -5.2023E-05 | -5.46681E-06 | -2.13599E-06 | -1.01137E-06 | 5.29283E-07 | -1.01048E-08 | 2.29263E-08 | 3.77051E-09 | -2.91382E-09 | -5.7271E-10 | 1.67573E-10 |
| 4 | -1 | 6.92962E-01 | -2.14312E-01 | 3.7145E-02 | 1.89918E-01 | -1.86167E-02 | -1.77961E-01 | -2.93481E-02 | 4.55048E-02 | 3.11194E-02 | -1.07792E-03 | -4.8821E-03 | -9.4948E-04 | -1.4243E-03 | 3.39654E-04 | -2.09821E-04 | -7.59384E-05 | 3.60345E-04 | -1.12086E-04 |
| 5 | -1 | 3.1545E-01 | -2.45522E-02 | -1.89487E-01 | 1.99201E-01 | 2.06705E-02 | -6.92218E-02 | -6.31861E-03 | 1.25152E-02 | 1.02201E-03 | 9.1113E-04 | -3.65568E-03 | -2.45682E-04 | 1.24669E-03 | 1.80187E-03 | -1.0778E-03 | 1.11293E-04 | -3.88815E-04 | 1.79774E-04 |
| 6 | -1 | 1.63846E-02 | 1.65871E-01 | -2.35314E-01 | 3.54453E-02 | 4.04705E-01 | -2.15907E-01 | -1.58792E-01 | -3.54278E-01 | 2.41688E-01 | 5.82157E-01 | -4.10333E-01 | -6.05553E-02 | 3.03635E-01 | -1.92363E-01 | -4.03585E-01 | 3.21327E-01 | 1.41783E-01 | -1.13676E-01 |
| 8 | -1 | 1.52996E-01 | -2.12702E+00 | 9.61093E+00 | -9.75058E+00 | -6.92205E+01 | 2.14113E+02 | -1.35133E+02 | 1.12882E+02 | -1.89615E+02 | -4.40495E+03 | 1.3028E+04 | -7.33513E+03 | -2.35749E+03 | -2.31149E+04 | 3.24004E+04 | 3.42609E+04 | -7.48174E+04 | 3.25371E+04 |
| 9 | -1 | 7.11765E-02 | -3.47624E-01 | 6.56037E-01 | -5.30104E-01 | 2.59025E-02 | -1.30307E-02 | 4.58319E-01 | -6.597E-01 | 2.90581E-01 | 1.83467E-01 | -1.06785E-01 | -9.26351E-02 | -8.0456E-02 | 1.27695E-01 | 4.03454E-02 | -7.82695E-02 | 2.83022E-02 | -4.11356E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.878 | mm | 0.00351 | printed | table 17 |
| bf | paraxial image distance from the last surface |  | 2.24 | mm | 0.00896 | printed | table 17, with the cover glass left out (its length in air) |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints 1 + K (KA) = 0 for all aspheric surfaces. The table has K = -1.
- B7 of surface 8 is printed as -6.92205E+00. It is read as -6.92205E+01. As printed, light on the
  axis is blurred over 0.16 mm. With the corrected power of ten it comes together within 0.0013 mm,
  and also in the rest of the field.
- The table was read by an AI from the text of the patent and traced before it was taken.
