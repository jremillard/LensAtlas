# Miniature camera lens, 5 elements, 1 mm, f/1.7

- lens: US8830591B2/example-5
- source: US8830591B2
- example: Example 5, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: odd asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1
- f_number: 1.7
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by FUJIFILM Corporation from the patent "Projection lens and projection
display apparatus". It has 5 elements and 9 aspheric surfaces. The focal length is 1 mm at f/1.7.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at a distance of 107.034 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -0.5704 | 0.3624 | 1.53389 / 56 | element 1, asphere |
| 2 | -4.7084 | 0.1443 | air | asphere |
| 3 | 2.7052 | 0.5268 | 1.63351 / 23.6 | element 2, asphere |
| 4 | -1.3277 | 0.434 | air | asphere |
| 5 | -0.653 | 0.3161 | 1.63351 / 23.6 | element 3, asphere |
| 6 | 3.2391 | 0.0421 | air | asphere |
| 7 | 0.7399 | 0.5268 | 1.53389 / 56 | element 4, asphere |
| 8 | -0.8568 | 1.5802 | air | asphere |
| 9 | 1.4952 | 0.4214 | 1.53389 / 56 | element 5, asphere |
| 10 | infinity | 0.0421 | air |  |
| 11 | infinity | 0.1475 | 1.52308 / 58.6 |  |
| 12 | infinity | -0.0087 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 1 | -1 | -6.9584E-02 | 4.5257E+00 | -6.6832E+00 | 1.0951E-01 | 4.3919E+00 | 4.7384E+00 | -4.5634E+00 |
| 2 | -1 | -1.8962E-02 | 3.2738E+00 | -4.1575E+00 | 3.3593E+00 | -2.9727E+00 | -5.6278E+00 | 1.382E+01 |
| 3 | -1 | -1.1185E-01 | 8.5566E-01 | -1.2298E+00 | -4.8532E+00 | 1.3715E+01 | 1.2008E+01 | -2.2228E+01 |
| 4 | -1 | -1.7964E-01 | 2.199E+00 | -6.9366E+00 | 1.716E+00 | 4.7631E+01 | -1.4445E+01 | -2.4968E+02 |
| 5 | -1 | -2.0654E-01 | 7.1876E+00 | -1.9522E+01 | 4.2954E+00 | 1.4693E+02 | -2.8609E+02 | -4.1942E+02 |
| 6 | -1 | -9.4168E-02 | 1.9635E+00 | -2.6073E+00 | -1.0572E+01 | 1.5162E+01 | 3.287E+01 | -1.201E+01 |
| 7 | -1 | -1.4146E-01 | 3.0825E-01 | -9.2017E+00 | 1.9195E+01 | 2.2816E+00 | -1.3292E+01 | -4.9838E+01 |
| 8 | -1 | 4.1401E-02 | -5.1101E-01 | 1.2539E+00 | 7.3307E-01 | -7.3582E+00 | -5.2324E+00 | 1.4493E+01 |
| 9 | -1.083125 | 0 | 1.4545E-02 | 0 | 0 | 0 | 0 | 0 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 1 | -1.0519E+01 | -3.456E+00 | 2.1339E+01 | 4.5836E+00 | -1.386E+01 | -2.8313E+00 | 1.9219E+00 |
| 2 | 4.0903E+01 | 1.8922E+01 | -1.0914E+02 | -1.7562E+02 | -1.2283E+02 | 3.2921E+02 | 6.0658E+02 |
| 3 | -2.4671E+01 | -9.5568E+00 | 6.3496E+01 | 5.3931E+01 | -1.0409E+02 | -2.3959E+01 | -1.2742E+02 |
| 4 | -1.2902E+02 | 8.3329E+02 | 2.203E+03 | -8.8354E+02 | -1.0162E+04 | -1.7459E+04 | 5.6657E+04 |
| 5 | 3.1326E+02 | 3.3784E+03 | 1.0618E+04 | -4.4986E+04 | -8.0947E+04 | 4.7916E+05 | -6.3922E+05 |
| 6 | 2.6229E+01 | 5.0531E+01 | -9.5554E+02 | -2.0835E+03 | 2.0203E+03 | 1.6951E+04 | 8.5121E+03 |
| 7 | 3.6145E+01 | 4.9264E+01 | 1.0164E+02 | -1.6304E+02 | -2.3684E+02 | 2.9903E+02 | -4.6855E+02 |
| 8 | 5.3223E+01 | 3.1313E+01 | -1.4418E+02 | -2.5607E+02 | 2.5626E+01 | 2.2177E+02 | 4.7799E+02 |
| 9 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

| surface | A17 | A18 | A19 | A20 |
|---|---|---|---|---|
| 1 | -6.97E+00 | 1.1837E+00 | 1.5381E+01 | -8.565E+00 |
| 2 | 3.8921E+01 | -1.0736E+03 | 1.5407E+02 | 2.8389E+02 |
| 3 | 3.3589E+02 | -6.5428E+02 | 1.309E+03 | -8.5624E+02 |
| 4 | 2.4903E+04 | -9.4788E+04 | -4.4737E+03 | 4.7562E+04 |
| 5 | 3.6588E+05 | -5.8137E+05 | 1.0453E+06 | -5.7846E+05 |
| 6 | -4.7177E+04 | -1.3379E+05 | 3.336E+05 | -1.8162E+05 |
| 7 | 5.6112E+02 | 6.0489E+03 | -1.4003E+04 | 8.0931E+03 |
| 8 | 1.4546E+03 | 1.5656E+02 | -6.9538E+03 | 5.0376E+03 |
| 9 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Image height 0.58 mm: no field angle is given for it.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
