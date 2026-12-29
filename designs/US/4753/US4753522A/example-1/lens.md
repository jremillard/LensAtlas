# Copying lens, 4 elements, 99.990 mm, f/16

- lens: US4753522A/example-1
- source: US4753522A
- example: Example 1, in text.md
- type: copying lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 99.990
- f_number: 16
- half_field_deg: 22
- wavelength_um: 0.5876
- reading: program
- magnification: 1

## Description

A copying lens by Ricoh Company, Ltd. from the patent "Plastic lens assembly for use in copying
machines". It has 4 elements with spherical surfaces only. The focal length is 99.990 mm at f/16,
with a half field of 22 degrees, at a magnification of 1.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 195.670117 from surface 1.
- Stop: 1.74 behind surface 4, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 22 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20.957 | 1.574 | 1.58972 | element 1 |
| 2 | -43.498 | 0.145 | air |  |
| 3 | -34.956 | 1.539 | 1.49394 | element 2 |
| 4 | 20.787 | 3.48 | air |  |
| 5 | -20.787 | 1.539 | 1.49394 | element 3 |
| 6 | 34.956 | 0.145 | air |  |
| 7 | 43.498 | 1.574 | 1.58972 | element 4 |
| 8 | -20.957 | 195.670116 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 99.990 | mm | 0.4 | printed | lens table of Example 1 in text.md |
| m | magnification, absolute value, object at the given distance |  | 1 |  | 0.5 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- The printed distance from object to image is 398.359 mm, the same at all three temperatures. The
  focal lengths of the first two elements are 24.202 and -26.152 mm.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Stop: the text says that the lens is symmetrical with respect to the aperture stop. The middle of
  the space is taken.
- This is the lens at 20 °C and 65% humidity.
- The patent does not print the object distance. The lens is symmetrical, so it is taken at a
  magnification of -1.
