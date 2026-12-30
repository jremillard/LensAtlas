# Four-mirror projection system for extreme ultraviolet light, NA 0.1, 1/4x, ring radius 30 mm

- lens: US6213610B1/working-example-1
- source: US6213610B1
- example: Working Example 1 (tables 1 and 2), in text.md
- type: lithography, mirrors
- elements: 4
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 1
- object: finite
- magnification: 0.2498
- numerical_aperture: 0.1
- object_field_mm: 120
- wavelength_um: 0.0134
- reading: AI

## Description

Projection system of Nikon for chip making at a wavelength of 13.4 nm. No glass lets this light
through, so there are only mirrors. Two mirrors make an intermediate image, two more make the final
one, four times smaller. A narrow arc of the mask is printed at a time while mask and wafer move.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- The wavelength is 13.4 nm. There is no glass.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 430.079395 from surface 1.
- Stop: surface 1.
- Numerical aperture at the object 0.025.
- Fields, object height in mm, in y: 118, 120, 122. They lie in a ring around the axis.
- Image: surface 7, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 328.252083 | air | aperture stop |
| 2 | even asphere | infinity | -567.459189 | mirror | Mirror M1 |
| 3 | even asphere | 1042.96191 | 871.304731 | mirror | Mirror M2 |
| 4 | sphere | infinity | 293.356081 | air | intermediate image |
| 5 | even asphere | 409.29671 | -547.201623 | mirror | Mirror M3 |
| 6 | even asphere | 655.87223 | 642.640534 | mirror | Mirror M4 |
| 7 | sphere | infinity |  |  | image |

All optical surfaces are mirrors.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | -8.80464E-10 | 5.71681E-15 | -6.49958E-20 | 4.58803E-25 |
| 3 | 0 | -4.70138E-11 | -8.17504E-17 | -2.03736E-23 | -6.78385E-28 |
| 5 | 0 | 8.32308E-09 | 1.03672E-13 | -1.7593E-17 | 7.00374E-21 |
| 6 | 0 | 1.62223E-11 | 6.92754E-17 | -6.22518E-22 | 1.93427E-26 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | 0.2498 |  | 0.000999 | printed | Table 1 |
| bf | distance from mirror M4 to the image |  | 642.640534 | mm | 2.57 | printed | WD in table 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Mirror system for extreme ultraviolet light. Only the ring around the axis is sharp, so rays on
  the axis say little.
- The aperture stop is the first surface. The table has two more flat rows, the stop and the
  intermediate image.
- Fields: the ring on the wafer has the radius 30 mm and a width of 1 mm. Heights at the object are
  four times as large.
- Corrected misprint: the term B (r^6) of mirror M1 is printed as 0.574681E-14. With it the light of
  a point in the ring spreads over 0.29 µm. With 0.571681E-14, one digit changed, it is 0.008 µm. No
  other single digit does as well.
- The table was read by an AI from the text of the patent and traced before it was taken.
