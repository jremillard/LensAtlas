# Projection lens, 5 elements, 1 mm, f/1.4

- lens: US8441736B2/example-1-3
- source: US8441736B2
- example: Example 1 3, in text.md
- type: projection lens
- elements: 5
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
apparatus". It has 5 elements with 4 aspheric surfaces. The focal length is 1 mm at f/1.4.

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
| 1 | 1.825 | 0.15 | 1.491 / 57.6 | asphere |
| 2 | 0.555 | 1.36 | air | asphere |
| 3 | infinity | 0.58 | air | mask, stop |
| 4 | 3.403 | 0.28 | 1.7995 / 42.2 |  |
| 5 | -3.679 | 1.46 | air |  |
| 6 | -1.513 | 0.06 | 1.8052 / 25.4 |  |
| 7 | 2.492 | 0.03 | air |  |
| 8 | 3.146 | 0.42 | 1.6779 / 55.3 | asphere |
| 9 | -1.415 | 0.01 | air | asphere |
| 10 | 4.844 | 0.76 | 1.4875 / 70.2 |  |
| 11 | -1.292 | 0.59 | air |  |
| 12 | infinity | 1.54 | 1.5163 / 64.1 | plane plate |
| 13 | infinity | -0.01256913 | air |  |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0 | -1.9194E-01 | 6.0434E-02 | -1.003E+00 | 1.9532E+00 | -1.9676E-02 | -3.3435E+00 | 3.5254E+00 | -1.239E+00 | 2.4894E-02 | 1.4104E-02 | 6.9466E-03 | 3.1683E-03 |
| 2 | -1 | -1.797E-01 | 2.4397E-02 | -9.1191E-02 | -6.4031E-01 | 1.9674E+00 | 1.7963E+00 | -7.5185E+00 | 5.2246E+00 | -3.0912E-01 | -1.8222E-01 | -9.5546E-02 | -4.6555E-02 |
| 8 | 0 | 0 | -3.8362E-02 | -1.6484E-02 | 4.7312E-02 | 4.6392E-02 | 1.5065E-02 | -1.6922E-02 | -3.0579E-02 | 0 | 0 | 0 | 0 |
| 9 | 0 | 0 | 5.9667E-02 | 7.5026E-02 | -4.1998E-02 | 1.3128E-03 | 6.5687E-02 | 7.574E-02 | 5.4662E-02 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.01 | printed | Table 3 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent scales all lengths so that the focal length is 1.
- The spaces are printed with two decimals only, so the calculated focal length can differ by up to
  1 %.
- The patent writes K where 1+K stands in the usual formula (1 is a sphere). Here 1 is subtracted.
- The table was read by an AI from the text of the patent and traced before it was taken.
