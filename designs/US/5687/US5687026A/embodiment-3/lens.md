# Zoom lens, 16 elements, 200 to 400 mm, f/4

- lens: US5687026A/embodiment-3
- source: US5687026A
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 200 to 400
- f_number: 4
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens capable of close range photography". It
has 16 elements with spherical surfaces only. The focal length is 200 to 400 mm at f/4. The table
gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d14 | d20 | d27 |
|---|---|---|---|---|---|---|
| 1 | 200 | 4 | not given | 60.34261 | 102.59773 | 215.358339 |
| 2 | 300 | 4 | not given | 75.56044 | 43.01099 | 259.727153 |
| 3 | 400 | 4 | not given | 59.81087 | 11.60168 | 306.885914 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 380.0709 | 5.6 | 1.90265 / 35.72 | element 1 |
| 2 | 193.1121 | 15.6 | 1.49782 / 82.52 | element 2 |
| 3 | -449.8209 | 0.7 | air |  |
| 4 | 178.7961 | 13.3 | 1.49782 / 82.52 | element 3 |
| 5 | -6306.5778 | 14.80274 | air |  |
| 6 | 158.2089 | 5.6 | 1.86994 / 39.82 | element 4 |
| 7 | 84.8455 | 19.6 | 1.593189 / 67.87 | element 5 |
| 8 | 725.9812 | 14.39242 | air |  |
| 9 | 1019.0275 | 4.4 | 1.622801 / 57.03 | element 6 |
| 10 | 64.8412 | 7 | 1.80384 / 33.89 | element 7 |
| 11 | 93.7253 | 12 | air |  |
| 12 | -120.883 | 4.4 | 1.620409 / 60.14 | element 8 |
| 13 | 162.9164 | 8.9 | 1.805182 / 25.41 | element 9 |
| 14 | -1040.3725 | d14 | air |  |
| 15 | infinity | 7.1 | air | stop |
| 16 | -151.2685 | 4.4 | 1.6172 / 54.01 | element 10 |
| 17 | -25594.985 | 4.4 | air |  |
| 18 | -310.2962 | 13.3 | 1.804109 / 46.54 | element 11 |
| 19 | -55.9137 | 3.6 | 1.622801 / 57.03 | element 12 |
| 20 | 209.5549 | d20 | air |  |
| 21 | 4012.2432 | 18 | 1.603001 / 65.42 | element 13 |
| 22 | -53.6192 | 4 | 1.86994 / 39.82 | element 14 |
| 23 | -179.779 | 2 | air |  |
| 24 | 768.2466 | 13 | 1.49782 / 82.52 | element 15 |
| 25 | -96.9107 | 0.5 | air |  |
| 26 | 316.4992 | 8 | 1.58144 / 40.76 | element 16 |
| 27 | -10563.8229 | d27 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 200 | mm | 0.8 | printed | lens table of Embodiment 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 215.3586 | mm | 0.861 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 300 | mm | 1.2 | printed | lens table of Embodiment 3 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 215.3586 | mm | 0.861 | printed | lens table of Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 400 | mm | 1.6 | printed | lens table of Embodiment 3 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 215.3586 | mm | 0.861 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf_2` (calculated 259.727),
  `bf_3` (calculated 306.886). The patent means something else, or the number was misread.
- Stop: the text puts it between the first and the second lens group; surface 15 is the plane
  surface there and moves with the second group.
- Bf: the patent prints the same back focus for all focal lengths. It fits only the shortest one.
  The first group is fixed and the third one moves, and with the calculated back focus the total
  length is the same at every position, so the printed value for the other positions is a misprint.
