# Zoom lens, 9 elements, 64.38 mm, f/3.13

- lens: US5179473A/embodiment-3
- source: US5179473A
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 64.38
- f_number: 3.13
- half_field_deg: 15.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 9 elements with spherical
surfaces only. The focal length is 64.38 mm at f/3.13, with a half field of 15.6 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 15.6 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 127.181 | 3.65 | 1.51825 / 64.1 | element 1 |
| 2 | 1675.586 | 0.15 | air |  |
| 3 | 53.831 | 2.4 | 1.71615 / 53.8 | element 2 |
| 4 | 31.903 | 13.38 | air |  |
| 5 | -75.273 | 2 | 1.72341 / 50.3 | element 3 |
| 6 | 97.047 | 0.15 | air |  |
| 7 | 61.114 | 5 | 1.70443 / 30.1 | element 4 |
| 8 | -484.365 | 69.27 | air |  |
| 9 | 141.192 | 4.5 | 1.69979 / 55.5 | element 5 |
| 10 | -99.292 | 1.44 | air |  |
| 11 | -56.75 | 5 | 1.51977 / 52.4 | element 6 |
| 12 | -155.115 | 21.35 | air |  |
| 13 | -53.441 | 5 | 1.76859 / 26.5 | element 7 |
| 14 | 256.296 | 1.46 | air |  |
| 15 | -393.012 | 8.45 | 1.72341 / 50.3 | element 8 |
| 16 | -59.587 | 0.15 | air |  |
| 17 | 310.345 | 6.85 | 1.71615 / 53.8 | element 9 |
| 18 | -74.5 | 122.785514 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 64.38 | mm | 0.258 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- The space after surface 8 of the patent is variable. The lens is given at one setting only, the
  first that the patent prints.
