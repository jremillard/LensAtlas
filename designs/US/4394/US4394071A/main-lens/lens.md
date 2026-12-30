# Camera lens, 4 elements, 100 mm, f/2.8

- lens: US4394071A/main-lens
- source: US4394071A
- example: main photo-taking lens in text.md
- type: camera lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 2.8
- half_field_deg: 29.65
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Canon, a Tessar form with its diaphragm behind the lens. The patent adds a lens
group behind it to make the focal length longer; this is the lens without that group. It has four
elements. The focal length is 100 mm at f/2.8.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 29.65 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 34.595 | 10.717 | 1.7725 / 49.6 | element 1 |
| 2 | 109.667 | 3.089 | air |  |
| 3 | -158.806 | 5.266 | 1.72151 / 29.2 | element 2 |
| 4 | 32.754 | 3.555 | air |  |
| 5 | 260.171 | 2.054 | 1.58144 / 40.7 | element 3 |
| 6 | 38.414 | 8.584 | 1.8061 / 40.9 | element 4 |
| 7 | -77.985 | 4.213 | air |  |
| 8 | infinity | 74.54317 | air | stop, to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | main photo-taking lens in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Radius 0 in the patent means flat.
- The patent prints a back focus of 77.152; from the table it is 74.543 behind the stop and 78.756
  behind the last lens. The focal length is right to 5 digits, so the printed back focus is counted
  from another place or is a misprint. Not compared.
- The table was read by an AI from the text of the patent and traced before it was taken.
