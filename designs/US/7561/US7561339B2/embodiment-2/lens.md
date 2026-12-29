# Stereo microscope objective, 6 elements, 100 mm

- lens: US7561339B2/embodiment-2
- source: US7561339B2
- example: Embodiment 2
- type: stereo microscope objective
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- wavelength_um: 0.5461
- reading: AI

## Description

A stereo microscope objective by Carl Zeiss MicroImaging GmbH from the patent "Objective for
stereomicroscopes". It has 6 elements with spherical surfaces only. The focal length is 100 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), the Abbe number as printed.
- Light comes from the side of the image and is focused on the specimen, as usual for microscope
  objectives. The patent lists the surfaces from the specimen, so the order is turned round here and
  all radii have the other sign. The remarks have the surface numbers of the patent's order, counted
  from 1.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter 47.
- Half field: 10.2 degrees at the weakest magnification.
- Specimen at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -51.9582 | 4 | 1.61664 / 44.27 | element 1, patent surface 10 |
| 2 | 107.4637 | 12 | 1.48794 / 84.07 | element 2, patent surface 9 |
| 3 | -71.2767 | 0.05 | air | patent surface 8 |
| 4 | 191.127 | 12 | 1.66883 / 35.73 | element 3, patent surface 7 |
| 5 | -244.083 | 0.4 | air | patent surface 6 |
| 6 | 77.7439 | 16.06 | 1.53019 / 76.58 | element 4, patent surface 5 |
| 7 | -344.713 | 8.158 | air | patent surface 4 |
| 8 | 88.2252 | 4 | 1.61664 / 44.27 | element 5, patent surface 3 |
| 9 | 30.0675 | 14.46 | 1.48794 / 84.07 | element 6, patent surface 2 |
| 10 | 258.513 | 61.806 | air | patent surface 1, to the specimen |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.51 | printed | table or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 61.806 | mm | 0.247 | printed | printed distance to the specimen |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The Abbe number of the first glass is printed as 8.07. The same glass has 84.07 elsewhere in the
  table.
- The focal length is printed as 100 mm. The table gives 80 mm, and the distance to the specimen
  agrees with that. So the 100 seems to be a misprint.
- **Doubtful value** `f` (calculated 80): The table itself gives 80, 20.00% from the printed value.
  The printed distance to the specimen agrees with the table, so the 100 mm seem to be a misprint
  for 80.
- The table was read by an AI from the text of the patent office, because the program could not read
  it. The printed values were calculated from it with a separate paraxial program. A second AI then
  compared this file with the patent.
- Aperture: it is the exit pupil of the objective and covers the beams for both eyes.
- Field: the patent prints a tangent of 0.18.
