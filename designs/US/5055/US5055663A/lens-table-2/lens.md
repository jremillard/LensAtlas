# Laser scanning lens, 5 elements, 100.09 mm, f/10

- lens: US5055663A/lens-table-2
- source: US5055663A
- example: Lens table 2, in text.md
- type: laser scanning lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 100.09
- f_number: 10
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A laser scanning lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Optical scanning
system and method for adjusting thereof". It has 5 elements with spherical surfaces only. The focal
length is 100.09 mm at f/10.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 64.27 from surface 1.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -36.557 | 16.4 | 1.73859 | element 1 |
| 2 | -54.705 | 1.15 | air |  |
| 3 | -86.653 | 18.6 | 1.72977 | element 2 |
| 4 | -73.184 | 0.2 | air |  |
| 5 | -549.899 | 14.6 | 1.72977 | element 3 |
| 6 | -146.496 | 0.2 | air |  |
| 7 | 172.227 | 16.1 | 1.72977 | element 4 |
| 8 | -3160.823 | 1.8 | air |  |
| 9 | 77.544 | 18.5 | 1.82718 | element 5 |
| 10 | 60.95 | 101.642029 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100.09 | mm | 0.4 | printed | lens table of Lens table 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
