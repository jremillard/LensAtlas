# Zoom lens, 14 elements, 100 to 300 mm, f/5.6

- lens: US4420226A/example-3
- source: US4420226A
- example: Example 3, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 100 to 300
- f_number: 5.6
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens of short total length". It has 14
elements with spherical surfaces only. The focal length is 100 to 300 mm at f/5.6. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d13 | d23 |
|---|---|---|---|---|---|---|---|
| 1 | 100 | 5.6 | not given | 5.4411 | 38.7685 | 27.2117 | 72.207597 |
| 2 | 200 | 5.6 | not given | 47.4411 | 19.7209 | 4.2593 | 72.207627 |
| 3 | 300 | 5.6 | not given | 61.4411 | 0.6732 | 9.3069 | 72.207937 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 142.15007 | 3 | 1.80518 / 25.4 | element 1 |
| 2 | 79.71789 | 7 | 1.58913 / 61.1 | element 2 |
| 3 | 2606.38884 | 0.2 | air |  |
| 4 | 112.27154 | 5 | 1.51633 / 64.1 | element 3 |
| 5 | 97257.98252 | d5 | air |  |
| 6 | -380.82601 | 1.5 | 1.6968 / 55.5 | element 4 |
| 7 | 53.09704 | 3.25966 | air |  |
| 8 | -62.61641 | 1.5 | 1.6968 / 55.5 | element 5 |
| 9 | 44.13338 | 3.59112 | 1.80518 / 25.4 | element 6 |
| 10 | 927.22035 | d10 | air |  |
| 11 | 122.46558 | 5.46909 | 1.53172 / 48.9 | element 7 |
| 12 | -34.69593 | 2.4 | 1.80518 / 25.4 | element 8 |
| 13 | -62.17982 | d13 | air |  |
| 14 | 37.00682 | 4 | 1.50137 / 56.4 | element 9 |
| 15 | 82.21954 | 1 | air |  |
| 16 | 53.52816 | 2.5 | 1.80518 / 25.4 | element 10 |
| 17 | 25.97685 | 3.95989 | 1.5927 / 35.3 | element 11 |
| 18 | 91.48706 | 40.55555 | air |  |
| 19 | 224.54666 | 3.5 | 1.64 / 60.1 | element 12 |
| 20 | -127.46254 | 4.91412 | air |  |
| 21 | -31.80175 | 1.5 | 1.7725 / 49.6 | element 13 |
| 22 | 280.30976 | 3.85319 | 1.64796 / 33.8 | element 14 |
| 23 | -64.12158 | d23 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 100 | mm | 0.4 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 200 | mm | 0.8 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 300 | mm | 1.2 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- All plots. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
- The index of element 14 is printed as 1.64796, in the other examples as 1.64769 for the same
  glass. With 1.64769 the printed focal lengths come out exactly, with 1.64796 they are 0.04 %
  smaller. The printed number is kept.
