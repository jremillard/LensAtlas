# Infrared lens, 5 elements, 3.82 mm, f/1.3

- lens: US11899172B2/embodiment-1
- source: US11899172B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: infrared lens
- elements: 5
- surfaces: even asphere
- materials: constant index
- configurations: 1
- object: finite
- focal_length_mm: 3.82
- f_number: 1.3
- half_field_deg: 36
- wavelength_um: 0.94
- reading: program

## Description

An infrared lens by LARGAN PRECISION CO., LTD. from the patent "Imaging optical lens assembly
including five lenses +−++−, −++−, −−++−, +−+++, +++−+, +−+−+, +−+−−, or −++−+ of refractive powers,
imaging apparatus and electronic device". It has 5 elements and 10 aspheric surfaces. The focal
length is 3.82 mm at f/1.3, with a half field of 36 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.94 um.
- The Abbe number is the one the patent prints, for the d line. No expected value depends on it.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 400 from surface 1.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 36.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -2.233 | 0.301 | 1.656 / 18.4 | element 1, asphere |
| 2 | -1.737 | 0.532 | air | asphere |
| 3 | infinity | -0.512 | air | stop |
| 4 | 1.998 | 0.55 | 1.656 / 18.4 | element 2, asphere |
| 5 | 1.609 | 0.775 | air | asphere |
| 6 | 4.752 | 0.684 | 1.656 / 18.4 | element 3, asphere |
| 7 | -6.625 | 1.072 | air | asphere |
| 8 | -1.452 | 0.362 | 1.656 / 18.4 | element 4, asphere |
| 9 | -1.354 | 0.047 | air | asphere |
| 10 | infinity | 0.167 | air |  |
| 11 | 4.026 | 0.688 | 1.656 / 18.4 | element 5, asphere |
| 12 | 1.963 | 0.7 | air | asphere |
| 13 | infinity | 0.145 | 1.508 / 64.2 |  |
| 14 | infinity | 0.228 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -1 | 7.9877E-02 | -5.2454E-02 | 4.6078E-02 | -2.0837E-02 | 5.1647E-03 | -6.5856E-04 | 3.2819E-05 |
| 2 | -1 | 1.3146E-01 | -1.0523E-01 | 1.1069E-01 | -7.9833E-02 | 4.2526E-02 | -1.5868E-02 | 3.7749E-03 |
| 4 | -1.1735 | -4.0402E-02 | 2.6238E-02 | -4.7845E-03 | -6.1209E-03 | 6.6113E-03 | -3.2431E-03 | 8.4087E-04 |
| 5 | -8.4712 | 2.2268E-02 | -4.2252E-02 | 4.3379E-02 | -3.032E-02 | 1.2503E-02 | -2.7929E-03 | 2.4609E-04 |
| 6 | 0 | -1.9547E-02 | 7.1904E-03 | -1.4913E-02 | 9.2518E-03 | -4.9746E-03 | 1.8599E-03 | -4.6972E-04 |
| 7 | -2.278 | -8.7145E-03 | -1.1412E-02 | 1.2008E-02 | -1.2988E-02 | 7.1883E-03 | -2.0405E-03 | 2.4251E-04 |
| 8 | -2.3602 | -3.7574E-02 | 4.4488E-02 | -1.2331E-01 | 2.1009E-01 | -1.7696E-01 | 8.656E-02 | -2.5612E-02 |
| 9 | -1 | 4.2286E-02 | 2.3715E-02 | -8.5067E-02 | 1.2383E-01 | -8.5835E-02 | 3.4504E-02 | -8.4042E-03 |
| 11 | -1 | -1.0002E-01 | 6.2876E-02 | -4.7844E-02 | 2.8928E-02 | -1.1929E-02 | 3.2042E-03 | -5.3057E-04 |
| 12 | -1 | -1.4864E-01 | 8.3423E-02 | -4.1482E-02 | 1.5043E-02 | -3.7595E-03 | 6.195E-04 | -6.353E-05 |

| surface | A18 | A20 |
|---|---|---|
| 1 | 0 | 0 |
| 2 | -4.927E-04 | 2.5596E-05 |
| 4 | -9.4447E-05 | 0 |
| 5 | 0 | 0 |
| 6 | 6.1345E-05 | 0 |
| 7 | 0 | 0 |
| 8 | 4.2993E-03 | -3.1782E-04 |
| 9 | 1.1513E-03 | -6.7713E-05 |
| 11 | 4.8848E-05 | -1.9066E-06 |
| 12 | 3.635E-06 | -8.7483E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.82 | mm | 0.0153 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 9.62 | mm | 0.077 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -28.67 | mm | 0.229 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 4.32 | mm | 0.0346 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 12.38 | mm | 0.099 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -6.72 | mm | 0.0538 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: wavelength.
