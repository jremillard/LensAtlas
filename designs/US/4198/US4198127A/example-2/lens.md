# Zoom lens, 12 elements, 70 to 136 mm, f/4

- lens: US4198127A/example-2
- source: US4198127A
- example: Example 2 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 70 to 136
- f_number: 4
- half_field_deg: 32.5 to 17.8
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Wide angle zoom lens system
having small distortion". It has 12 elements with spherical surfaces only. The focal length is 70 to
136 mm at f/4, with a half field of 32.5 to 17.8 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: 3.5 behind surface 12, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d18 | d24 |
|---|---|---|---|---|---|---|
| 1 | 70 | 4 | 32.5 | 60.36 | 5.86 | 76.69078 |
| 2 | 100 | 4 | not given | 23.56 | 4.16 | 100.3621 |
| 3 | 136 | 4 | 17.8 | 1.08 | 1.02 | 130.6202 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 168.33 | 8 | 1.72916 / 54.7 | element 1 |
| 2 | -782.774 | 0.2 | air |  |
| 3 | 2715.789 | 3 | 1.834 / 37.2 | element 2 |
| 4 | 43.959 | 13.29 | air |  |
| 5 | -208.971 | 2.8 | 1.60311 / 60.7 | element 3 |
| 6 | 185.614 | 5.49 | air |  |
| 7 | 84.033 | 6.5 | 1.80518 / 25.4 | element 4 |
| 8 | 775.489 | d8 | air |  |
| 9 | 95.906 | 6.2 | 1.7725 / 49.6 | element 5 |
| 10 | -216.111 | 0.2 | air |  |
| 11 | 51.461 | 8.45 | 1.713 / 53.9 | element 6 |
| 12 | 124.383 | 7 | air |  |
| 13 | -176.03 | 12.42 | 1.80518 / 25.4 | element 7 |
| 14 | 44.197 | 4.7 | air |  |
| 15 | -1124.508 | 4 | 1.6516 / 58.6 | element 8 |
| 16 | -179.493 | 0.2 | air |  |
| 17 | 175.463 | 5 | 1.62041 / 60.3 | element 9 |
| 18 | -76.901 | d18 | air |  |
| 19 | -373.767 | 4 | 1.59551 / 39.2 | element 10 |
| 20 | -71.425 | 0.2 | air |  |
| 21 | -102.632 | 2 | 1.816 / 46.6 | element 11 |
| 22 | 66.416 | 1.2 | air |  |
| 23 | 90.267 | 4.5 | 1.804 / 46.6 | element 12 |
| 24 | -374.321 | d24 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 70 | mm | 0.28 | printed | Example 2 in text.md |
| f_2 | focal length | position 2 | 100 | mm | 0.4 | printed | Example 2 in text.md |
| f_3 | focal length | position 3 | 136 | mm | 0.544 | printed | Example 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent numbers the extra lens with primes. Here the surfaces are counted through, so the later
  numbers are two higher than in the patent.
- Check with real rays: at the printed F-numbers all light from the middle of the picture meets
  within 0.019 mm of the axis, after refocusing.
- The table was read by an AI from the text of the patent and traced before it was taken.
