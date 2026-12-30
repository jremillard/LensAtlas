# Projection lens, 5 elements, 1 mm, f/1.4

- lens: US8441736B2/comparative-example-3
- source: US8441736B2
- example: Comparative example 3, in text.md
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
| 1 | 1.753 | 0.15 | 1.491 / 57.6 | asphere |
| 2 | 0.659 | 1.7 | air | asphere |
| 3 | infinity | 0.9 | air | mask, stop |
| 4 | 1.539 | 0.35 | 1.6069 / 37.9 |  |
| 5 | -9.65 | 1.09 | air |  |
| 6 | -0.938 | 0.06 | 1.8467 / 23.8 |  |
| 7 | 4.004 | 0 | air |  |
| 8 | 4.13 | 0.47 | 1.713 / 53.9 |  |
| 9 | -1.141 | 0.01 | air |  |
| 10 | 1.425 | 0.48 | 1.491 / 57.6 | asphere |
| 11 | -3.991 | 0.46 | air | asphere |
| 12 | infinity | 1.54 | 1.5163 / 64.1 | plane plate |
| 13 | infinity | -0.003939306 | air |  |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0 | -1.2692E-01 | -3.7693E-02 | -9.3956E-01 | 2.0555E+00 | -5.806E-02 | -3.4249E+00 | 3.566E+00 | -1.2554E+00 | 3.1053E-02 | 1.8421E-02 | 9.3036E-03 | 4.2929E-03 |
| 2 | -1 | -1.3408E-01 | -8.5769E-02 | 1.1393E-02 | -6.0226E-01 | 2.0039E+00 | 1.8231E+00 | -7.6313E+00 | 5.3009E+00 | -3.2188E-01 | -1.9071E-01 | -1.0047E-01 | -4.9146E-02 |
| 10 | 0 | 0 | -5.44E-02 | -3.4578E-02 | 6.9349E-02 | -3.612E-02 | -3.8393E-02 | 1.1149E-03 | 1.7011E-02 | 0 | 0 | 0 | 0 |
| 11 | 0 | 0 | 4.3135E-02 | 5.5315E-02 | -1.0194E-01 | 9.7777E-03 | 3.8552E-02 | 3.4088E-03 | -1.2395E-02 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.01 | printed | Table 6 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent scales all lengths so that the focal length is 1.
- The spaces are printed with two decimals only, so the calculated focal length can differ by up to
  1 %.
- The patent writes K where 1+K stands in the usual formula (1 is a sphere). Here 1 is subtracted.
- The table was read by an AI from the text of the patent and traced before it was taken.
