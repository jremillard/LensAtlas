# Projection lens, 6 elements, 1 mm, f/1.4

- lens: US8345354B2/example-1
- source: US8345354B2
- example: Example 1, in text.md
- type: projection lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 1.4
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens by Fujifilm from the patent "Lens for projection and projection-type display
apparatus". It has 6 elements with 4 aspheric surfaces. The focal length is 1 mm at f/1.4.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.076 | 0.15 | 1.491 / 57.6 | asphere |
| 2 | 0.596 | 1.5 | air | asphere |
| 3 | infinity | 0.36 | air | mask, stop |
| 4 | 1.971 | 0.3 | 1.7234 / 38.0 |  |
| 5 | -5.978 | 1.23 | air |  |
| 6 | -1.057 | 0.06 | 1.8052 / 25.4 |  |
| 7 | 2.995 | 0.03 | air |  |
| 8 | 4.023 | 0.47 | 1.5163 / 64.1 |  |
| 9 | -1.241 | 0.01 | air |  |
| 10 | 2.581 | 0.53 | 1.4875 / 70.2 |  |
| 11 | -1.874 | 0.01 | air |  |
| 12 | 2.027 | 0.28 | 1.491 / 57.6 | asphere |
| 13 | 10.189 | 0.54 | air | asphere |
| 14 | infinity | 1.54 | 1.5163 / 64.1 | plane plate |
| 15 | infinity | 0.005618386 | air |  |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0 | -2.036285E-01 | 1.460843E-01 | -9.539754E-01 | 1.860924E+00 | -2.886551E-02 | -3.32299E+00 | 3.534032E+00 | -1.237622E+00 | 2.546227E-02 | 1.445367E-02 | 7.126354E-03 | 3.228488E-03 |
| 2 | -1 | -2.100422E-01 | 1.316499E-01 | -1.268034E-01 | -5.027304E-01 | 1.89013E+00 | 1.625919E+00 | -7.546776E+00 | 5.304482E+00 | -2.235082E-01 | -1.23416E-01 | -6.223058E-02 | -2.957825E-02 |
| 12 | 0 | 0 | -5.625299E-02 | 3.760522E-02 | -6.833509E-02 | -7.433341E-03 | -2.175293E-02 | 5.69356E-03 | -4.18737E-02 | 0 | 0 | 0 | 0 |
| 13 | 0 | 0 | -2.203896E-02 | 5.812136E-02 | -7.846308E-02 | -3.719954E-03 | -4.687628E-02 | -2.365584E-04 | 3.730573E-03 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.01 | printed | Table 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent scales all lengths so that the focal length is 1.
- The spaces are printed with two decimals only, so the calculated focal length can differ by up to
  1 %.
- The patent writes K where 1+K stands in the usual formula (1 is a sphere). Here 1 is subtracted.
- The table was read by an AI from the text of the patent and traced before it was taken.
