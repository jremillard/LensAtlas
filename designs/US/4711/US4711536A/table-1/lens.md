# Lens with color splitting prism for a scanner, 4 elements, 100 mm, f/5.6

- lens: US4711536A/table-1
- source: US4711536A
- example: TABLE 1 in text.md
- type: scanner lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 100
- f_number: 5.6
- half_field_deg: 14.4
- magnification: -1/10.59
- wavelength_um: 0.54607
- reading: AI

## Description

A lens by Ricoh that makes a picture of a sheet of paper on three solid state image sensors. It has
four elements in three groups; the thick block behind it is the prism that splits the light into
three colors. The last plate is the protective glass of the sensor.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 546.07 nm.

## System

- Object at a distance of 1150.953 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 14.4 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 40.8811 | 12.3943 | 1.7762 / 49.42 | element 1 |
| 2 | 605.5802 | 7.1967 | air |  |
| 3 | -97.463 | 4.6778 | 1.72311 / 29.29 | element 2 |
| 4 | 32.8888 | 2.8787 | air |  |
| 5 | 1277.6297 | 5.9972 | 1.58482 / 40.47 | element 3 |
| 6 | 36.873 | 9.3957 | 1.83945 / 42.48 | element 4 |
| 7 | -76.9644 | 13.9935 | air |  |
| 8 | infinity | 59.9723 | 1.51825 / 63.93 |  |
| 9 | infinity | 24.1546 | air |  |
| 10 | infinity | 1.3994 | 1.51825 / 63.93 |  |
| 11 | infinity | 2.218902 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | TABLE 1 in text.md |
| m | magnification |  | -0.09443 |  | 0.003 | printed | TABLE 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The sheet lies on a glass plate of 9.9954 mm (1.51825 / 63.93), 1144.3693 mm in front of surface
  1. The plate is left out here and its thickness in air, 6.583 mm, is added to the object distance;
  the magnification is then -0.0945, as printed (-1/10.59).
- The indexes are for the green line e (546 nm).
- The image distance behind the protective glass is not printed; it is calculated.
- The table was read by an AI from the text of the patent and traced before it was taken.
