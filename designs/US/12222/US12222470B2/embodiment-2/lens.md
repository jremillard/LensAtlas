# Miniature camera lens, 6 elements, 3.364 mm, f/2.736

- lens: US12222470B2/embodiment-2
- source: US12222470B2
- example: Embodiment 2, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: constant index
- configurations: 1
- object: infinity
- focal_length_mm: 3.364
- f_number: 2.736
- half_field_deg: 38.5
- wavelength_um: 0.55
- reading: program

## Description

A miniature camera lens by AAC Optics (Suzhou) Co., Ltd. from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 3.364 mm at f/2.736, with a half field
of 38.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.55 um (the Abbe numbers are at the d line).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: -0.118 in front of surface 1, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 38.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.523 | 0.395 | 1.5352 / 56.08 | element 1, asphere |
| 2 | 6.266 | 0.445 | air | asphere |
| 3 | 11.587 | 0.3 | 1.6713 / 19.24 | element 2, asphere |
| 4 | 2.872 | 0.109 | air | asphere |
| 5 | 4.242 | 0.421 | 1.5354 / 55.91 | element 3, asphere |
| 6 | 44.631 | 0.174 | air | asphere |
| 7 | -1.529 | 0.3 | 1.6506 / 21.14 | element 4, asphere |
| 8 | -1.948 | 0.069 | air | asphere |
| 9 | 2.985 | 0.572 | 1.5353 / 55.96 | element 5, asphere |
| 10 | -11.403 | 0.086 | air | asphere |
| 11 | 1.085 | 0.43 | 1.5598 / 39.66 | element 6, asphere |
| 12 | 0.703 | 0.313 | air | asphere |
| 13 | infinity | 0.21 | 1.5163 / 64.14 |  |
| 14 | infinity | 0.611 | air | to the image |

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | -6.7598E-03 | -1.8785E-01 | 3.3888E+00 | -3.8018E+01 | 2.4427E+02 | -9.4648E+02 | 2.1768E+03 |
| 2 | 0 | -5.3967E-02 | -2.8063E-03 | -1.1661E+00 | 1.1221E+01 | -7.0837E+01 | 2.6885E+02 | -6.0017E+02 |
| 3 | 0 | -1.5831E-01 | 5.0099E-02 | -8.4688E-01 | 3.0353E+00 | -6.2525E+00 | 4.2587E+00 | 6.4339E+00 |
| 4 | 0 | -1.5376E-01 | 2.5413E-01 | -6.7289E-01 | 6.0417E-01 | 1.9732E+00 | -7.4225E+00 | 1.056E+01 |
| 5 | 0 | -1.5095E-01 | -1.4137E-01 | 1.9108E+00 | -8.2455E+00 | 1.9815E+01 | -2.8369E+01 | 2.3752E+01 |
| 6 | 0 | -1.5843E-01 | 4.0405E-02 | 3.2285E-01 | -1.2301E+00 | 2.4973E+00 | -3.3379E+00 | 2.9066E+00 |
| 7 | 0.039599 | -2.7641E-01 | 2.2335E+00 | -7.4747E+00 | 1.6942E+01 | -2.543E+01 | 2.4686E+01 | -1.4792E+01 |
| 8 | 0.30877 | -4.04E-01 | 1.7278E+00 | -4.5174E+00 | 7.9981E+00 | -9.2253E+00 | 6.8338E+00 | -3.1179E+00 |
| 9 | 0.4576 | 1.6203E-01 | -4.4773E-01 | 4.6995E-01 | -2.342E-01 | -1.4104E-02 | 7.0003E-02 | -3.1101E-02 |
| 10 | 15.673 | 4.9548E-01 | -1.143E+00 | 1.5104E+00 | -1.2407E+00 | 6.5019E-01 | -2.1858E-01 | 4.5685E-02 |
| 11 | -4.0488 | -3.2585E-01 | -3.2319E-02 | 2.4275E-01 | -1.666E-01 | 5.4943E-02 | -9.7328E-03 | 8.5566E-04 |
| 12 | -3.562 | -2.6972E-01 | 1.9773E-01 | -9.9285E-02 | 3.1365E-02 | -5.096E-03 | 1.7199E-05 | 1.4082E-04 |

| surface | A18 | A20 |
|---|---|---|
| 1 | -2.7385E+03 | 1.4511E+03 |
| 2 | 7.2197E+02 | -3.6077E+02 |
| 3 | -1.3135E+01 | 6.7785E+00 |
| 4 | -7.1788E+00 | 1.9408E+00 |
| 5 | -1.0647E+01 | 1.944E+00 |
| 6 | -1.4487E+00 | 3.0529E-01 |
| 7 | 4.9486E+00 | -7.0573E-01 |
| 8 | 7.9459E-01 | -8.6617E-02 |
| 9 | 5.8193E-03 | -4.1373E-04 |
| 10 | -5.3985E-03 | 2.7496E-04 |
| 11 | -2.2632E-05 | -8.3596E-07 |
| 12 | -2.168E-05 | 1.0766E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.364 | mm | 0.0135 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A_6 of surface 7 is printed 2.3350E+00. It is read as 2.2335E+00 (one digit lost, one added): a
  free fit of this one number gives 2.232, and the spot halfway out in the field shrinks from 176 µm
  to 2 µm.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
