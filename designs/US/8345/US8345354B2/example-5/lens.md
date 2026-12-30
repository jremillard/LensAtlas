# Projection lens, 6 elements, 1 mm, f/1.4

- lens: US8345354B2/example-5
- source: US8345354B2
- example: Example 5, in text.md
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
| 1 | 2.13 | 0.15 | 1.491 / 57.6 | asphere |
| 2 | 0.55 | 1.52 | air | asphere |
| 3 | infinity | 0 | air | mask, stop |
| 4 | 1.336 | 0.39 | 1.72 / 43.7 |  |
| 5 | 37.388 | 1.35 | air |  |
| 6 | -0.542 | 0.06 | 1.8052 / 25.4 |  |
| 7 | -3.108 | 0.02 | air |  |
| 8 | -2.468 | 0.48 | 1.5163 / 64.1 |  |
| 9 | -0.719 | 0.01 | air |  |
| 10 | 1.386 | 0.65 | 1.4875 / 70.2 |  |
| 11 | -5.719 | 0.01 | air |  |
| 12 | 1.848 | 0.21 | 1.491 / 57.6 | asphere |
| 13 | 8.249 | 0.55 | air | asphere |
| 14 | infinity | 1.54 | 1.5163 / 64.1 | plane plate |
| 15 | infinity | -0.01468492 | air |  |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0 | -1.49766E-01 | 7.413793E-02 | -9.736763E-01 | 1.896506E+00 | -2.417086E-02 | -3.334207E+00 | 3.536537E+00 | -1.238885E+00 | 2.692512E-02 | 1.558278E-02 | 7.789865E-03 | 3.567452E-03 |
| 2 | -1 | -1.63183E-01 | 1.409167E-01 | -1.624759E-01 | -5.697741E-01 | 1.848181E+00 | 1.620035E+00 | -7.559253E+00 | 5.306084E+00 | -2.317715E-01 | -1.296279E-01 | -6.611049E-02 | -3.172791E-02 |
| 12 | 0 | 0 | -5.849441E-02 | 3.485991E-02 | -6.212584E-02 | -1.055966E-02 | -3.393616E-02 | -3.255063E-03 | -4.566054E-02 | 0 | 0 | 0 | 0 |
| 13 | 0 | 0 | 4.234118E-02 | 9.703144E-02 | -6.590297E-02 | -1.469057E-03 | -4.466862E-02 | 4.371219E-04 | 3.269438E-03 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.01 | printed | Table 5 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent scales all lengths so that the focal length is 1.
- The spaces are printed with two decimals only, so the calculated focal length can differ by up to
  1 %.
- The patent writes K where 1+K stands in the usual formula (1 is a sphere). Here 1 is subtracted.
- The table was read by an AI from the text of the patent and traced before it was taken.
