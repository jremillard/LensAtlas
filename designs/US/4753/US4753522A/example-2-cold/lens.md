# Copying lens with plastic elements at -40 °C, 6 elements, 99.91 mm, f/16

- lens: US4753522A/example-2-cold
- source: US4753522A
- example: Example 2 at -40 °C, in text.md
- type: copying lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 99.91
- f_number: 16
- half_field_deg: 22
- wavelength_um: 0.5876
- reading: AI

## Description

A copying lens by Ricoh Company, Ltd. from the patent "Plastic lens assembly for use in copying
machines". It has 6 elements with spherical surfaces only. The focal length is 99.91 mm at f/16,
with a half field of 22 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: 0.658 behind surface 6, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 22 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 24.183 | 4.831 | 1.64 | element 1 |
| 2 | 30.987 | 0.077 | air |  |
| 3 | 25.367 | 3.927 | 1.59342 | element 2 |
| 4 | 17.333 | 0.659 | air |  |
| 5 | -33.364 | 2.806 | 1.49969 | element 3 |
| 6 | -23.476 | 1.316 | air |  |
| 7 | 23.476 | 2.806 | 1.49969 | element 4 |
| 8 | 33.364 | 0.659 | air |  |
| 9 | -17.333 | 3.927 | 1.59342 | element 5 |
| 10 | -25.367 | 0.077 | air |  |
| 11 | -30.987 | 4.831 | 1.64 | element 6 |
| 12 | -24.183 | 89.18405 | air | to the image |

Materials are the refractive index. The patent prints no Abbe numbers.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 99.91 | mm | 0.4 | printed | Example 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The lens of example 2 at -40 °C and 5 % humidity. Elements 2 to 5 are plastic and change their
  shape and index; elements 1 and 6 are glass.
- Misprint corrected: the radius of surface 9 is printed as -17.233 and taken as -17.333. The lens
  is symmetric, surface 4 has 17.333, and the focal length is then exactly 99.910 mm.
- Stop: the text says that the lens is symmetric about the aperture stop, so it is in the middle.
- The table was read by an AI from the text of the patent and traced before it was taken.
