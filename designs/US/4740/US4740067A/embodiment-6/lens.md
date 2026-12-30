# Projection lens, 6 elements, 31.9 mm, f/4

- lens: US4740067A/embodiment-6
- source: US4740067A
- example: Embodiment 6 (Table 6) in text.md
- type: projection lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 31.9
- f_number: 4
- half_field_deg: 17.9
- magnification: -0.042
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens by Minolta Camera Kabushiki Kaisha from the patent "Projection lens system". It
throws microfilm onto the screen of a reader; the image is turned by a prism in front of the lens,
so the stop lies at the front. It has 6 elements with spherical surfaces only and a glass plate. The
focal length is 31.9 mm at f/4.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 792.608 from surface 1.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 17.9 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 15.157 | 3.49 | 1.6779 / 53.38 | element 1, stop |
| 2 | -7.968 | 1.19 | 1.7106 / 43.25 | element 2 |
| 3 | 60.317 | 2.28 | air |  |
| 4 | 48.695 | 1 | 1.7856 / 42.81 | element 3 |
| 5 | 14.551 | 7 | air |  |
| 6 | 653.048 | 3.9 | 1.61762 / 52.7 | element 4 |
| 7 | -25.236 | 0.5 | air |  |
| 8 | 18.4 | 4.5 | 1.6779 / 55.38 | element 5 |
| 9 | -35.247 | 3 | air |  |
| 10 | -22.388 | 1.5 | 1.6815 / 36.64 | element 6 |
| 11 | 17.113 | 11 | air |  |
| 12 | infinity | 3 | 1.5168 / 64.12 |  |
| 13 | infinity | 1.187869 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 31.9 | mm | 0.128 | printed | Embodiment 6 (Table 6) in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent does not print the object distance. It is calculated from the magnification, -0.042.
  The object is the screen, the image is the microfilm.
- The printed total length is 42.860, the numbers of the table add up to 42.360. So one distance may
  be 0.5 too small; it does not change the focal length visibly if it is one of the last.
- The text prints 55.38 for the Abbe number of the glass with the index 1.67790; elsewhere it is
  53.38.
- The table was read by an AI from the text of the patent and traced before it was taken.
