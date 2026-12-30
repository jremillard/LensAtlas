# Projection lens, 6 elements, 32.4 mm, f/4

- lens: US4740067A/embodiment-2
- source: US4740067A
- example: Embodiment 2 (Table 2) in text.md
- type: projection lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 32.4
- f_number: 4
- half_field_deg: 15
- magnification: -0.042
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens by Minolta Camera Kabushiki Kaisha from the patent "Projection lens system". It
throws microfilm onto the screen of a reader; the image is turned by a prism in front of the lens,
so the stop lies at the front. It has 6 elements with spherical surfaces only and a glass plate. The
focal length is 32.4 mm at f/4.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 796.317 from surface 1.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 15 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 13.652 | 3.548 | 1.67003 / 47.15 | element 1, stop |
| 2 | -9.605 | 1.214 | 1.70154 / 41.15 | element 2 |
| 3 | 21.472 | 2.322 | air |  |
| 4 | 20.56 | 1.012 | 1.7856 / 42.81 | element 3 |
| 5 | 11.207 | 9.958 | air |  |
| 6 | 34.761 | 3.5 | 1.60311 / 60.74 | element 4 |
| 7 | -23.823 | 1.012 | air |  |
| 8 | 13.853 | 5.5 | 1.65844 / 50.88 | element 5 |
| 9 | -28.684 | 1.215 | 1.6815 / 36.64 | element 6 |
| 10 | 9.859 | 13.162 | air |  |
| 11 | infinity | 3 | 1.5168 / 64.12 |  |
| 12 | infinity | 3.46181 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 32.4 | mm | 0.13 | printed | Embodiment 2 (Table 2) in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent does not print the object distance. It is calculated from the magnification, -0.042.
  The object is the screen, the image is the microfilm.
- The printed total length and the printed ratios of focal lengths follow from the table: SUM T =
  45.444 f1/f = 1.72 f4/f = -3.42 r4/r5 = 1.83 f34/f = 0.68.
- The table was read by an AI from the text of the patent and traced before it was taken.
