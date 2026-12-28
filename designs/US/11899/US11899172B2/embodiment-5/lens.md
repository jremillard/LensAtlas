# Infrared lens, 5 elements, 3.44 mm, f/1.12

- lens: US11899172B2/embodiment-5
- source: US11899172B2
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: infrared lens
- elements: 5
- surfaces: even asphere
- materials: constant index
- configurations: 1
- object: finite
- focal_length_mm: 3.44
- f_number: 1.12
- half_field_deg: 39
- wavelength_um: 0.94
- reading: program

## Description

An infrared lens by LARGAN PRECISION CO., LTD. from the patent "Imaging optical lens assembly
including five lenses +−++−, −++−, −−++−, +−+++, +++−+, +−+−+, +−+−−, or −++−+ of refractive powers,
imaging apparatus and electronic device". It has 5 elements and 10 aspheric surfaces. The focal
length is 3.44 mm at f/1.12, with a half field of 39 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.94 um.
- The Abbe number is the one the patent prints, for the d line. No expected value depends on it.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 350 from surface 1.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 39.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -3.09 | 0.4 | 1.617 / 23.5 | element 1, asphere |
| 2 | -2.017 | 0.392 | air | asphere |
| 3 | infinity | -0.362 | air | stop |
| 4 | 2.35 | 0.55 | 1.634 / 20.4 | element 2, asphere |
| 5 | 1.617 | 0.315 | air | asphere |
| 6 | infinity | 0.3 | air |  |
| 7 | 4.139 | 0.841 | 1.617 / 23.5 | element 3, asphere |
| 8 | -5.402 | 1.025 | air | asphere |
| 9 | -1.289 | 0.42 | 1.634 / 20.4 | element 4, asphere |
| 10 | -1.451 | 0.03 | air | asphere |
| 11 | 1.639 | 0.72 | 1.634 / 20.4 | element 5, asphere |
| 12 | 1.391 | 0.7 | air | asphere |
| 13 | infinity | 0.21 | 1.508 / 64.2 |  |
| 14 | infinity | 0.287 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 5.1854E-02 | -5.4329E-03 | 4.14E-03 | -1.4628E-03 | 2.4393E-04 | -3.5434E-05 | 8.3616E-06 |
| 2 | -1 | 1.3704E-01 | -1.0352E-01 | 1.1343E-01 | -8.8739E-02 | 4.6434E-02 | -1.4999E-02 | 2.6787E-03 |
| 4 | -1.8907 | -1.9118E-02 | 1.3558E-02 | -8.8502E-03 | 4.0217E-03 | -1.1942E-03 | 1.4144E-04 | 0 |
| 5 | -8.001 | 7.8597E-04 | -1.6145E-02 | 1.1101E-02 | -9.192E-03 | 4.2309E-03 | -1.0297E-03 | 1.0761E-04 |
| 7 | 0 | -2.3317E-02 | 1.5384E-02 | -2.9718E-02 | 2.5399E-02 | -1.468E-02 | 4.6109E-03 | -6.429E-04 |
| 8 | -4.8421 | -1.0482E-02 | 6.0435E-03 | -1.4767E-02 | 1.1797E-02 | -6.7709E-03 | 2.5424E-03 | -5.1638E-04 |
| 9 | -4.958 | 5.75E-02 | -2.3535E-01 | 3.155E-01 | -2.5743E-01 | 1.4383E-01 | -5.1828E-02 | 1.1125E-02 |
| 10 | -1 | 5.5205E-02 | -5.9424E-02 | 5.7647E-02 | -3.3361E-02 | 1.3144E-02 | -1.8796E-03 | -4.2172E-04 |
| 11 | -1 | -2.3356E-01 | 1.4886E-01 | -8.8445E-02 | 3.8916E-02 | -1.1942E-02 | 2.476E-03 | -3.2948E-04 |
| 12 | -1 | -2.0079E-01 | 1.1218E-01 | -5.6557E-02 | 2.151E-02 | -5.7889E-03 | 1.0508E-03 | -1.2136E-04 |

| surface | A18 | A20 |
|---|---|---|
| 1 | -9.7197E-07 | 0 |
| 2 | -2.0024E-04 | 0 |
| 4 | 0 | 0 |
| 5 | 0 | 0 |
| 7 | 2.7719E-05 | 0 |
| 8 | 4.4004E-05 | 0 |
| 9 | -1.2573E-03 | 5.4381E-05 |
| 10 | 1.5967E-04 | -1.3352E-05 |
| 11 | 2.5505E-05 | -8.7985E-07 |
| 12 | 8.0018E-06 | -2.28E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.44 | mm | 0.0138 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 8.24 | mm | 0.0659 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -11.54 | mm | 0.0923 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 3.93 | mm | 0.0314 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 7453.97 | mm | 59.6 | printed | TABLE-US-00012 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 114.55 | mm | 0.916 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: wavelength.
- **Doubtful value** `f_element4` (calculated 3066.41): element 4 is almost afocal (f about 7450),
  so its focal length is hypersensitive to rounding.
