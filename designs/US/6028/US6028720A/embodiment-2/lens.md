# Telephoto lens, 6 elements, 151.4 mm, f/5.6

- lens: US6028720A/embodiment-2
- source: US6028720A
- example: Embodiment 2, in text.md
- type: telephoto lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 151.4
- f_number: 5.6
- half_field_deg: not given
- wavelength_um: 0.5461
- reading: program

## Description

A telephoto lens by Jos. Schneider Optische Werke Kreuznach GmbH Co. KG from the patent "High
resolution objective for large-format photography". It has 6 elements with spherical surfaces only.
The focal length is 151.4 mm at f/5.6.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), see the notes. The Abbe number is at the e line too.

## System

- Object at infinity.
- Stop: 8.68 behind surface 5, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 34.28 | 9.7 | 1.6808 / 55.1 | element 1 |
| 2 | 181.92 | 2.9 | 1.6167 / 44.2 | element 2 |
| 3 | 27.68 | 2.4 | air |  |
| 4 | 68.56 | 2.5 | 1.4891 / 70.2 | element 3 |
| 5 | 130.55 | 17.36 | air |  |
| 6 | -59.48 | 2.7 | 1.4891 / 70.2 | element 4 |
| 7 | -33.08 | 1.9 | air |  |
| 8 | -22.24 | 2.8 | 1.6167 / 44.2 | element 5 |
| 9 | -173.12 | 9 | 1.6808 / 55.1 | element 6 |
| 10 | -29.98 | 129.413883 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 151.4 | mm | 0.606 | printed | lens table of Embodiment 2 in text.md |
| bf | paraxial focus from the last surface of the table |  | 129.6 | mm | 0.518 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text says that it is between the third and the fourth lens.
- Index: The patent prints the index as ne and says that its glass data are based on the e line.
