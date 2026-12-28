# Zoom lens, 10 elements, 1 to 9.42 mm, f/3.58 to 5.79

- lens: US7924509B2/embodiment-1
- source: US7924509B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 9.42
- f_number: 3.58 to 5.79
- half_field_deg: 43.56 to 4.81
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Sony Corporation from the patent "Variable focal length lens system and imaging
apparatus". It has 10 elements and 6 aspheric surfaces. The focal length is 1 to 9.42 mm at f/3.58
to 5.79, with a half field of 43.56 to 4.81 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d16 | d18 | d20 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 3.58 | 43.56 | 0.079 | 2.499 | 0.541 | 1.189 | 0.182604 |
| 2 | 2.101 | 4.38 | 20.97 | 1.394 | 1.18 | 1.006 | 1.508 | 0.181714 |
| 3 | 9.42 | 5.79 | 4.81 | 4.346 | 0.056 | 3.103 | 0.528 | 0.182285 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 6.5315 | 0.226 | 1.84666 / 23.83 | element 1 |
| 2 | 4.5115 | 0.74 | 1.497 / 81.6 | element 2 |
| 3 | 32.5526 | 0.034 | air |  |
| 4 | 6.0493 | 0.456 | 1.755 / 52.3 | element 3 |
| 5 | 23.2039 | d5 | air |  |
| 6 | 9.6836 | 0.18 | 1.85135 / 40.1 | element 4, asphere |
| 7 | 1.0206 | 0.557 | air | asphere |
| 8 | 38.331 | 0.079 | 1.618 / 63.39 | element 5 |
| 9 | 1.9169 | 0.332 | 2.00178 / 19.32 | element 6 |
| 10 | 5.0807 | d10 | air | asphere |
| 11 | infinity | 0.09 | air | stop |
| 12 | 1.0195 | 0.521 | 1.7433 / 49.22 | element 7, asphere |
| 13 | infinity | 0.09 | 1.76182 / 26.61 | element 8 |
| 14 | 0.9781 | 0.072 | air |  |
| 15 | 3.4011 | 0.239 | 1.56384 / 60.83 | element 9 |
| 16 | -1.9726 | d16 | air |  |
| 17 | 3.1029 | 0.365 | 1.55332 / 71.67 | element 10, asphere |
| 18 | -225.5158 | d18 | air | asphere |
| 19 | infinity | 0.21 | 1.5168 / 64.2 |  |
| 20 | infinity | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 1.35472E-02 | -3.64466E-02 | 1.51641E-02 | -2.20023E-03 |
| 7 | -0.8858 | 1.3854E-01 | 5.59594E-02 | -1.75884E-02 | -5.35794E-02 |
| 10 | 0 | -4.49927E-02 | -6.53602E-03 | -3.44701E-03 | 1.5578E-02 |
| 12 | -0.5974 | -8.92823E-03 | 9.30879E-02 | -3.81389E-01 | 7.77461E-01 |
| 17 | 6.5825 | -2.70797E-02 | -2.54666E-02 | 1.1332E-02 | -2.38724E-02 |
| 18 | 0 | 9.13264E-04 | -2.13113E-02 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.182 | mm | 0.006 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 2.101 | mm | 0.0084 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.182 | mm | 0.006 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 9.42 | mm | 0.0377 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.182 | mm | 0.006 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  aspheric terms.
