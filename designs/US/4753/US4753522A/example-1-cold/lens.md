# Copying lens, 4 elements, 99.981 mm, f/16

- lens: US4753522A/example-1-cold
- source: US4753522A
- example: Example 1 at -40 °C, in text.md
- type: copying lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 99.981
- f_number: 16
- half_field_deg: 22
- wavelength_um: 0.5876
- reading: program
- magnification: 1

## Description

A copying lens by Ricoh Company, Ltd. from the patent "Plastic lens assembly for use in copying
machines". It has 4 elements with spherical surfaces only. The focal length is 99.981 mm at f/16,
with a half field of 22 degrees, at a magnification of 1.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 195.672085 from surface 1.
- Stop: 1.74 behind surface 4, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 22 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20.856 | 1.566 | 1.59814 | element 1 |
| 2 | -43.289 | 0.145 | air |  |
| 3 | -34.723 | 1.529 | 1.50163 | element 2 |
| 4 | 20.649 | 3.48 | air |  |
| 5 | -20.649 | 1.529 | 1.50163 | element 3 |
| 6 | 34.723 | 0.145 | air |  |
| 7 | 43.289 | 1.566 | 1.59814 | element 4 |
| 8 | -20.856 | 195.672086 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 99.981 | mm | 0.4 | printed | lens table of Example 1 at -40 °C in text.md |
| m | magnification, absolute value, object at the given distance |  | 1 |  | 0.5 | printed | lens table of Example 1 at -40 °C in text.md |

## Printed but not compared

- The printed distance from object to image is 398.359 mm, the same at all three temperatures.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Stop: the text says that the lens is symmetrical with respect to the aperture stop. The middle of
  the space is taken.
- This is Example 1 at -40 °C and 5% humidity.
- The patent does not print the object distance. The lens is symmetrical, so it is taken at a
  magnification of -1.
