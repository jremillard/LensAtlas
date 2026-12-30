# Optical disc lens or collimator, 4 elements, 0.779 mm, f/2.8

- lens: US8611024B2/example-2
- source: US8611024B2
- example: Example 2, in text.md
- type: optical disc lens or collimator
- elements: 4
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.779
- f_number: 2.8
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

An optical disc lens or collimator by Fujifilm Corporation from the patent "Image pickup lens and
image pickup apparatus". It has 4 elements and 6 aspheric surfaces. The focal length is 0.779 mm at
f/2.8.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14.2808 | 1.1 | 1.7762 / 49.6 | element 1 |
| 2 | 4.0261 | 2.5809 | air |  |
| 3 | -1.3404 | 1.1 | 1.5334 / 55.4 | element 2, asphere |
| 4 | -41.2413 | 0.4439 | air | asphere |
| 5 | 2.9699 | 2.0426 | 1.61965 / 25.5 | element 3, asphere |
| 6 | -8.3166 | 0.4117 | air | asphere |
| 7 | infinity | 0.2733 | air | stop |
| 8 | 30.5099 | 1.6279 | 1.5334 / 55.4 | element 4, asphere |
| 9 | -0.9705 | 1.802443 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 3 | -1 | 3.3357E-01 | -9.83453E-02 | 8.63131E-03 | -5.45666E-04 | -2.98053E-03 | 1.43857E-03 | 1.12224E-04 |
| 4 | -1 | 7.3149E-01 | -5.08833E-01 | 3.7977E-01 | 2.85766E-01 | -1.89737E-01 | -2.40832E-01 | -3.23068E-02 |
| 5 | -1 | 3.34294E-01 | -3.19687E-01 | 3.17482E-01 | 3.20584E-02 | -3.55659E-01 | 3.06128E-01 | -1.02942E-01 |
| 6 | -1 | 1.90033E-02 | 1.86217E-01 | -3.53576E-01 | 7.70796E-02 | 5.1142E-01 | -4.10396E-01 | -7.11653E-02 |
| 8 | -1 | 1.19652E-01 | -1.3468E+00 | 2.51179E+00 | 1.7486E+01 | -1.15878E+02 | 2.56728E+02 | -2.50056E+02 |
| 9 | -1 | 1.06413E-01 | -8.90215E-01 | 2.8523E+00 | -4.10034E+00 | 1.64776E+00 | 9.19673E-01 | 1.25999E+00 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 3 | -4.54416E-05 | -1.22838E-05 | -2.95927E-06 | -1.40839E-06 | 8.91248E-07 | -4.37492E-08 | 3.33282E-08 |
| 4 | 8.17282E-02 | 5.7003E-02 | -1.40622E-02 | 1.08576E-02 | -9.52693E-03 | -4.98453E-03 | -1.87038E-03 |
| 5 | 3.19689E-02 | -2.82553E-02 | 4.19182E-03 | -5.63791E-03 | 4.95716E-03 | 3.52898E-03 | 1.5684E-03 |
| 6 | -3.37841E-01 | 3.71833E-01 | 5.58673E-01 | -3.32209E-01 | -1.6471E-01 | -3.8038E-02 | -9.41914E-02 |
| 8 | 3.45578E+02 | 4.35775E+01 | -5.16246E+03 | 1.20155E+04 | -4.9117E+03 | -7.33789E+02 | -2.60044E+04 |
| 9 | -1.23668E+00 | -4.79543E+00 | 5.98199E+00 | -1.27982E+00 | -4.77247E-02 | -7.04569E-01 | -1.56526E-02 |

| surface | A17 | A18 | A19 | A20 |
|---|---|---|---|---|
| 3 | 2.9808E-09 | -4.32151E-09 | -6.20097E-10 | 2.33163E-10 |
| 4 | 8.18598E-04 | 8.86584E-04 | 6.31574E-04 | -3.6773E-04 |
| 5 | -2.37055E-03 | 1.0838E-04 | -5.87375E-04 | 3.58905E-04 |
| 6 | -1.7651E-01 | 3.70926E-01 | 5.82457E-02 | -1.23027E-01 |
| 8 | 2.74933E+04 | 4.10152E+04 | -7.44402E+04 | 3.05126E+04 |
| 9 | 3.49044E-01 | -5.91671E-02 | 3.9381E-03 | -1.3359E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.779 | mm | 0.006 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- The field is the one the patent names for the invention as a whole, not next to the table.
