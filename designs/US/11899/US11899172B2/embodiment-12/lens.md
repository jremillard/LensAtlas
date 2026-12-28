# Infrared lens, 5 elements, 3.49 mm, f/1.12

- lens: US11899172B2/embodiment-12
- source: US11899172B2
- example: Embodiment 12, TABLE-US-00033 in text.md
- type: infrared lens
- elements: 5
- surfaces: even asphere
- materials: constant index
- configurations: 1
- object: finite
- focal_length_mm: 3.49
- f_number: 1.12
- half_field_deg: 39
- wavelength_um: 0.94
- reading: program

## Description

An infrared lens by LARGAN PRECISION CO., LTD. from the patent "Imaging optical lens assembly
including five lenses +−++−, −++−, −−++−, +−+++, +++−+, +−+−+, +−+−−, or −++−+ of refractive powers,
imaging apparatus and electronic device". It has 5 elements and 10 aspheric surfaces. The focal
length is 3.49 mm at f/1.12, with a half field of 39 degrees.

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
| 1 | 4.137 | 0.522 | 1.634 / 20.4 | element 1, asphere |
| 2 | -2.363 | 0.009 | air | asphere |
| 3 | infinity | 0.041 | air | stop |
| 4 | -6.168 | 0.3 | 1.525 / 55.9 | element 2, asphere |
| 5 | 1.502 | 0.21 | air | asphere |
| 6 | infinity | 0.216 | air |  |
| 7 | 2.848 | 1.12 | 1.634 / 20.4 | element 3, asphere |
| 8 | -6.495 | 0.641 | air | asphere |
| 9 | -1.427 | 0.536 | 1.634 / 20.4 | element 4, asphere |
| 10 | -1.667 | 0.075 | air | asphere |
| 11 | 2.027 | 0.808 | 1.634 / 20.4 | element 5, asphere |
| 12 | 1.652 | 0.6 | air | asphere |
| 13 | infinity | 0.21 | 1.508 / 64.2 |  |
| 14 | infinity | 0.315 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -50.781 | 6.8581E-02 | -8.69E-02 | 4.5787E-02 | -1.0138E-02 | 7.7648E-04 | 0 | 0 |
| 2 | -24.897 | 3.6638E-02 | -5.4636E-02 | 4.7118E-02 | -1.4628E-02 | 1.6952E-03 | 0 | 0 |
| 4 | 9.9076 | 5.2986E-02 | -1.5262E-02 | 3.5082E-02 | -2.1839E-02 | 5.3994E-03 | -4.9083E-04 | 0 |
| 5 | -11.535 | -2.5945E-02 | 1.6992E-02 | -1.7794E-02 | 4.1376E-03 | -4.47E-05 | -6.6635E-05 | 0 |
| 7 | -1 | -5.4409E-02 | 2.3612E-02 | -2.0013E-02 | 1.1319E-02 | -7.6696E-03 | 2.9069E-03 | -3.8167E-04 |
| 8 | -25.33 | -1.9043E-02 | -7.2529E-03 | 1.2717E-02 | -1.3069E-02 | 5.7079E-03 | -9.3988E-04 | 3.6242E-05 |
| 9 | -8.1022 | -1.8606E-01 | 1.7485E-01 | -1.4077E-01 | 8.6883E-02 | -4.2257E-02 | 1.8412E-02 | -6.134E-03 |
| 10 | -0.66335 | -1.8518E-01 | 4.6103E-01 | -6.5294E-01 | 6.1325E-01 | -3.8427E-01 | 1.5838E-01 | -4.09E-02 |
| 11 | -19.488 | -9.4744E-02 | 9.8139E-02 | -8.8556E-02 | 4.1839E-02 | -8.3649E-03 | -1.0212E-03 | 8.5361E-04 |
| 12 | -0.6176 | -1.9062E-01 | 1.1288E-01 | -6.3925E-02 | 2.6305E-02 | -7.6509E-03 | 1.5183E-03 | -1.9572E-04 |

| surface | A18 | A20 |
|---|---|---|
| 1 | 0 | 0 |
| 2 | 0 | 0 |
| 4 | 0 | 0 |
| 5 | 0 | 0 |
| 7 | 0 | 0 |
| 8 | 0 | 0 |
| 9 | 1.2028E-03 | -9.9315E-05 |
| 10 | 5.9618E-03 | -3.7208E-04 |
| 11 | -1.5393E-04 | 9.3748E-06 |
| 12 | 1.4781E-05 | -4.9647E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.49 | mm | 0.014 | printed | TABLE-US-00033 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.45 | mm | 0.0196 | printed | TABLE-US-00033 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -2.27 | mm | 0.0182 | printed | TABLE-US-00033 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 3.27 | mm | 0.0262 | printed | TABLE-US-00033 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -116.66 | mm | 0.933 | printed | TABLE-US-00033 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -86.42 | mm | 0.691 | printed | TABLE-US-00033 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: wavelength.
