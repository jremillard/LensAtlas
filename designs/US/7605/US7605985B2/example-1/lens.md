# Projection lens, 16 elements, 1 to 1.46 mm, f/2.8

- lens: US7605985B2/example-1
- source: US7605985B2
- example: Example 1 in text.md
- type: projection lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 1.46
- f_number: 2.8
- half_field_deg: 28.3 to 20.1
- wavelength_um: 0.5876
- reading: program

## Description

A projection lens by Fujinon Corporartion from the patent "Projection zoom lens and projection type
display device". It has 16 elements with spherical surfaces only. The focal length is 1 to 1.46 mm
at f/2.8. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: behind surface 20, at the distance s20 in the table, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d14 | d18 | d20 | s20 | d30 | d34 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 2.8 | 28.3 | 1.0995 | 0.7216 | 2.4685 | 1.062 | 0.1450 | 0.062 | -0.0001 |
| 2 | 1.255 | 2.8 | 23.2 | 0.8286 | 0.4373 | 1.8915 | 1.7616 | 1.1497 | 0.4944 | -0.0001 |
| 3 | 1.46 | 2.8 | 20.1 | 0.6929 | 0.5656 | 1.0971 | 2.1479 | 1.8602 | 0.9099 | -0 |

The spaces d change between the positions. Their numbers are those of the surface before them. s20 is
the part of d20 in front of the stop.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.969 | 0.3403 | 1.7725 / 49.6 | element 1 |
| 2 | 23.0869 | 0.0084 | air |  |
| 3 | 4.2759 | 0.1088 | 1.497 / 81.6 | element 2 |
| 4 | 1.597 | 0.4594 | air |  |
| 5 | 49.572 | 0.1004 | 1.497 / 81.6 | element 3 |
| 6 | 2.0115 | 0.3775 | air |  |
| 7 | -5.0098 | 0.0962 | 1.80518 / 25.4 | element 4 |
| 8 | 3.0802 | d8 | air |  |
| 9 | -6.185 | 0.2501 | 1.80518 / 25.4 | element 5 |
| 10 | -2.8429 | 0.0084 | air |  |
| 11 | 2.9169 | 0.1349 | 1.8061 / 40.9 | element 6 |
| 12 | 5.0736 | 0.0209 | air |  |
| 13 | 2.5806 | 0.0837 | 1.51633 / 64.1 | element 7 |
| 14 | 1.8348 | d14 | air |  |
| 15 | -23.0837 | 0.0732 | 1.497 / 81.6 | element 8 |
| 16 | 4.4488 | 0.021 | air |  |
| 17 | 2.8273 | 0.1838 | 1.56384 / 60.7 | element 9 |
| 18 | infinity | d18 | air |  |
| 19 | 4.5106 | 0.2459 | 1.497 / 81.6 | element 10 |
| 20 | -4.5106 | d20 | air |  |
| 21 | 1.6316 | 0.0586 | 1.51633 / 64.1 | element 11 |
| 22 | 1.2957 | 0.3607 | air |  |
| 23 | -1.0008 | 0.069 | 1.83481 / 42.7 | element 12 |
| 24 | -50.9456 | 0.0383 | air |  |
| 25 | infinity | 0.21 | 1.497 / 81.6 | element 13 |
| 26 | -1.5358 | 0.0071 | air |  |
| 27 | -6.9341 | 0.2544 | 1.497 / 81.6 | element 14 |
| 28 | -1.4451 | 0.0071 | air |  |
| 29 | -12.4824 | 0.1862 | 1.497 / 81.6 | element 15 |
| 30 | -2.1616 | d30 | air |  |
| 31 | 2.799 | 0.2099 | 1.497 / 81.6 | element 16 |
| 32 | -14.6746 | 0.5841 | air |  |
| 33 | infinity | 2.82 | 1.68893 / 31.1 |  |
| 34 | infinity | d34 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | the lens table of Example 1 |
| f_2 | focal length | position 2 | 1.255 | mm | 0.006 | printed | the lens table of Example 1 |
| f_3 | focal length | position 3 | 1.46 | mm | 0.006 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US07605985-1.ZMX` from the page [projectors](https://www.lens-designs.com/projectors) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- An AI read the variable spaces from the text of the patent.
- The patent has the stop as a surface of its own in the space behind surface 20: 0.1450, 1.1497 and
  1.8602 behind surface 20 at the three positions.
- The Zemax file is 16 times as large as the lens in the patent.
- Field: the plots of the patent are labelled up to these angles.
