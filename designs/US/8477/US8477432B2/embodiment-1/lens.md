# Small camera lens, 5 elements

- lens: US8477432B2/embodiment-1
- source: US8477432B2
- example: Embodiment 1 (Tables 1 and 2), in text.md
- type: camera lens, small sensor
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: not given
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens with five aspheric plastic elements by Hon Hai.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- F-number: not given in the text. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.76761 | 1.227525 | 1.54347 / 56.803163 | element 1, asphere |
| 2 | 1.985065 | 2.419714 | air | asphere |
| 3 | infinity | 0.2276181 | air | stop |
| 4 | 5.087649 | 1.766788 | 1.54347 / 56.803163 | element 2, asphere |
| 5 | -3.22008 | 1.001133 | air | asphere |
| 6 | -6.394318 | 0.9849292 | 1.607265 / 26.646671 | element 3, asphere |
| 7 | 3.530633 | 0.3620726 | air | asphere |
| 8 | 6.96977 | 2.351847 | 1.54347 / 56.803163 | element 4, asphere |
| 9 | -3.10395 | 0.697683 | air | asphere |
| 10 | 6.244694 | 1.988088 | 1.54347 / 56.803163 | element 5, asphere |
| 11 | 3.587133 | 1.1396505 | air | asphere |
| 12 | infinity | 0.8 | 1.516800 / 64.167336 | filter |
| 13 | infinity | 0.0999999 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 2.4106109E-03 | -1.8990806E-04 | 1.1636243E-05 | 3.9274314E-06 | 2.4205416E-07 | -1.7242477E-07 | 1.1807571E-08 |
| 2 | 0 | 4.6120323E-03 | -2.4766047E-03 | 7.1327911E-04 | -1.0719334E-04 | -9.566162E-06 | 1.1007364E-05 | -3.3898525E-06 |
| 4 | 0 | -3.9616961E-03 | -4.7863231E-04 | -1.681847E-04 | -5.8180059E-05 | -1.4796841E-05 | -2.833782E-06 | -1.9400314E-08 |
| 5 | 0 | 2.0637898E-03 | -1.3917755E-03 | 1.833684E-04 | -3.9608406E-05 | -1.6646191E-05 | -2.5042084E-06 | 8.3195195E-07 |
| 6 | 0 | -9.0115872E-03 | 6.8776313E-04 | -6.0184327E-04 | 1.0472931E-04 | -3.1010755E-06 | -9.6424018E-06 | 1.979966E-06 |
| 7 | 0 | -9.5824785E-03 | 9.5046125E-05 | 1.2817692E-04 | -5.4738553E-05 | -1.2397944E-06 | 2.0712973E-06 | -2.0180435E-07 |
| 8 | 0 | 2.685668E-03 | 3.2112709E-04 | -5.3868095E-05 | 5.5466937E-06 | 7.5671075E-07 | -1.6625968E-07 | 8.4599716E-09 |
| 9 | 0 | 6.0148274E-03 | 6.04279E-04 | 8.8346465E-05 | -7.0081627E-06 | 6.2736265E-07 | 3.9907995E-07 | -2.9214952E-08 |
| 10 | 0 | -8.5666512E-03 | 4.4798086E-04 | -1.2063937E-05 | 3.2626591E-07 | -1.0307008E-08 | -1.9183477E-09 | 4.3153059E-10 |
| 11 | 0 | -2.0188012E-02 | 4.0042845E-04 | -1.8051688E-05 | 3.1777995E-07 | 5.565237E-08 | -2.2375765E-11 | -7.6909728E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial image distance from the last surface |  | 0.0999999 | mm | 0.05 | printed | Table 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
