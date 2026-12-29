# Microscope zoom lens, 14 elements, 1 to 18.3 mm

- lens: US6320702B1/embodiment-2
- source: US6320702B1
- example: Embodiment 2
- type: microscope zoom lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 1 to 18.3
- half_field_deg: 10.2 to 0.56
- f_number: 17.73 to 52.36
- wavelength_um: 0.5876
- reading: AI

## Description

A microscope zoom lens by Nikon Corporation from the patent "Afocal zoom lens, and microscope having
the lens". It has 14 elements with spherical surfaces only. The focal length is 1 to 18.3 mm. The
table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- The surfaces are in the order of the patent.
- The patent prints this lens scaled to a focal length of 1. The unit is called mm here.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the last thickness is calculated, the paraxial focus at position 1.

| position | focal length | F-number | half field (deg) | d1 | d2 | d3 |
|---|---|---|---|---|---|---|
| 1 | 1 | 17.73 | 10.2 | 0.04798 | 1.48026 | 0.06562 |
| 2 | 18.3 | 52.36 | 0.56 | 0.93879 | 0.05433 | 0.60073 |

The other spaces are the same at every position.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.0063 | 0.0317 | 1.75692 / 31.62 | element 1 |
| 2 | 0.9657 | 0.0433 | 1.49782 / 82.52 | element 2 |
| 3 | -3.5103 | 0.0033 | air |  |
| 4 | 0.7616 | 0.0417 | 1.49782 / 82.52 | element 3 |
| 5 | 1.6809 | d1 | air |  |
| 6 | 0.5664 | 0.0417 | 1.84666 / 23.82 | element 4 |
| 7 | -0.7192 | 0.0167 | 1.67 / 57.36 | element 5 |
| 8 | 0.2667 | 0.0333 | air |  |
| 9 | -0.3924 | 0.0233 | 1.90265 / 35.72 | element 6 |
| 10 | 7.902 | d2 | air |  |
| 11 | 91.3902 | 0.0333 | 1.60311 / 60.68 | element 7 |
| 12 | -0.9107 | 0.0033 | air |  |
| 13 | 0.5465 | 0.025 | 1.7552 / 27.51 | element 8 |
| 14 | 0.2851 | 0.05 | 1.5924 / 68.33 | element 9 |
| 15 | -1.4346 | d3 | air |  |
| 16 | -0.6143 | 0.025 | 1.7495 / 35.29 | element 10 |
| 17 | 1.6535 | 0.05 | air |  |
| 18 | 4.1104 | 0.0417 | 1.84666 / 23.82 | element 11 |
| 19 | -0.3196 | 0.025 | 1.62004 / 36.26 | element 12 |
| 20 | 0.7303 | 1 | air |  |
| 21 | 3.1703 | 0.0333 | 1.7552 / 27.61 | element 13 |
| 22 | 1.7016 | 0.05 | 1.593189 / 67.87 | element 14 |
| 23 | -3.7548 | 3.3052 | air | to the paraxial focus |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.51 | printed | "Whole factors" at the top of the table |
| f_2 | focal length | position 2 | 18.3 | mm | 0.0732 | printed | "Whole factors" at the top of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The zoom is afocal. The printed focal lengths, 1 and 18.3, are those with the imaging lens of
  table 4, so that lens is added here (surfaces 21 to 23), 1 unit behind the zoom. The patent does
  not give this distance. The focal length does not depend on it.
- The table was read by an AI from the text of the patent office, because the program could not read
  it. The printed values were calculated from it with a separate paraxial program. A second AI then
  compared this file with the patent.
- Field: the patent prints an image height of 0.18 for every focal length, and the angles follow
  from it.
- Aperture: the plots of the patent are labelled with these F-numbers.
