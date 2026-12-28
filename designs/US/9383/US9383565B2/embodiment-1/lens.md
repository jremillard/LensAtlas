# Telephoto lens, 3 elements, 195.02 mm, f/11.11

- lens: US9383565B2/embodiment-1
- source: US9383565B2
- example: Embodiment 1, TABLE-US-00002 in text.md
- type: telephoto lens
- elements: 3
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 195.02
- f_number: 11.11
- half_field_deg: 3.23
- wavelength_um: 0.5461
- reading: program

## Description

A telephoto lens by Carl Zeiss Microscopy GmbH from the patent "Tube shield lens unit". It has 3
elements with spherical surfaces only. The focal length is 195.02 mm at f/11.11, with a half field
of 3.23 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the e line (546.1 nm).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 3.23 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 180 | air | stop |
| 2 | 244.082 | 4.1 | 1.489 / 70.2 | element 1 |
| 3 | -230.574 | 0.504 | air |  |
| 4 | 95.7844 | 2.58 | 1.652 / 33.6 | element 2 |
| 5 | 58.2937 | 4.8 | 1.489 / 70.2 | element 3 |
| 6 | 153.9989 | 185 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 195.02 | mm | 0.78 | printed | TABLE-US-00002 or the text next to it |
| ih | image height of the chief ray, magnitude | 3.23 deg | 11 | mm | 0.22 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  image height, focal length, stop, wavelength.
- The first surface is the entrance pupil. The F-number is f divided by the printed 17.55 mm pupil
  diameter; the half field is the printed incidence angle w = 3.23 deg and the image height half the
  field number 22. This is a microscope tube lens.
