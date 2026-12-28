# Wide-angle lens, 6 elements, 0.56 mm, f/2.25

- lens: US12372754B2/embodiment-2
- source: US12372754B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.56
- f_number: 2.25
- half_field_deg: 104.45
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens from the patent "Optical lens assembly and a photographing module". It has 6
elements and 10 aspheric surfaces. The focal length is 0.56 mm at f/2.25, with a half field of
104.45 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 104.45 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5.27 | 0.599 | 1.804 / 46.5 | element 1 |
| 2 | 0.97 | 0.999 | air |  |
| 3 | -1.545 | 0.454 | 1.544 / 56 | element 2, asphere |
| 4 | 2.423 | 0.041 | air | asphere |
| 5 | 1.998 | 0.542 | 1.671 / 19.2 | element 3, asphere |
| 6 | -4.479 | 0.19 | air | asphere |
| 7 | infinity | -0.015 | air | stop |
| 8 | 0.819 | 0.527 | 1.544 / 56 | element 4, asphere |
| 9 | -0.627 | 0.086 | air | asphere |
| 10 | -0.366 | 0.268 | 1.661 / 20.4 | element 5, asphere |
| 11 | -1.075 | 0.033 | air | asphere |
| 12 | 0.777 | 0.53 | 1.544 / 56 | element 6, asphere |
| 13 | 3.102 | 0.312 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | 1.2322 | 1.1481E-01 | 5.4202E-03 | -1.5024E-02 | -6.6354E-02 | -4.8056E-02 | 8.0132E-02 | 4.0038E-02 |
| 4 | -12.722 | -9.4634E-02 | -3.3652E-01 | -3.0905E-01 | -1.1537E-01 | 4.7984E-02 | -1.7356E-01 | 5.7837E-03 |
| 5 | -13.574 | 8.9272E-02 | 3.1318E-02 | 1.3303E-01 | 1.3303E-01 | 1.8828E+00 | 6.8885E-01 | -5.1247E+00 |
| 6 | -27.889 | 4.0746E-03 | 9.5158E-01 | 1.5611E+00 | 3.1432E+00 | 1.94E+01 | 2.1183E+01 | 2.7452E+02 |
| 8 | -21.544 | 3.5335E+00 | -4.1564E+01 | 3.0756E+02 | -1.5121E+03 | 2.6341E+03 | -1.3472E+04 | 2.8929E+04 |
| 9 | -5.8995 | -3.9565E+00 | 1.7924E+01 | -9.0458E+01 | 1.6996E+02 | -1.2562E+02 | -8.9673E+02 | 4.0733E+03 |
| 10 | -4.5864 | -4.6847E+00 | 5.66E+01 | -3.5455E+02 | 8.6926E+02 | -1.3132E+02 | -5.2727E+01 | -2.3321E+02 |
| 11 | -11.748 | 9.2595E-01 | 6.296E+00 | -2.5897E+01 | 2.2068E+01 | 3.0455E-01 | 1.9311E+02 | -3.0328E+02 |
| 12 | -4.2151 | -2.9411E-01 | 3.494E+00 | -1.1435E+01 | 1.8724E+01 | -6.2288E+00 | -3.3521E+01 | 4.3624E+01 |
| 13 | -99.816 | 2.337E-02 | -2.3981E-01 | 3.1071E+00 | -2.0408E+00 | -8.3064E+00 | 6.4365E+00 | 2.3532E+00 |

| surface | A18 | A20 |
|---|---|---|
| 3 | -1.5732E-02 | -2.033E-01 |
| 4 | 5.1439E-01 | 2.1682E+00 |
| 5 | -2.301E+01 | -2.5387E+01 |
| 6 | -5.854E+02 | -9.5116E+03 |
| 8 | 9.4623E+04 | -4.7799E+05 |
| 9 | -2.2232E+03 | -2.5062E+04 |
| 10 | 1.3218E+03 | -2.1977E+04 |
| 11 | 6.999E+02 | 1.4018E+03 |
| 12 | 5.6273E+00 | -1.9764E+01 |
| 13 | -2.5679E+00 | 9.9174E+00 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.56 | mm | 0.006 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -1.57 | mm | 0.0126 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -1.66 | mm | 0.0133 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 2.11 | mm | 0.0169 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 0.75 | mm | 0.006 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -0.98 | mm | 0.00784 | printed | TABLE-US-00003 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 1.76 | mm | 0.0141 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
- **Doubtful value** `f_element3` (calculated 2.13071): printed 2.11 vs 2.131 from the table
  (high-dispersion index, likely other wavelength).
- **Doubtful value** `f_element5` (calculated -0.988189): printed -0.98 vs -0.988, same cause.
