# Telephoto lens, 5 elements, 509.7 to 600 mm, f/4.5

- lens: US4037935A/example-3
- source: US4037935A
- example: Example 3, table 5 in text.md
- type: telephoto lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 509.7 to 600
- f_number: 4.5
- wavelength_um: 0.5876
- reading: AI

## Description

A long telephoto lens by Canon, 600 mm f/4.5, from the patent "High-speed adjustable focus telephoto
objective lens". The front lens group of fluorite and glass stands still. To focus, only the small
and light rear group moves back, so the lens does not get longer and its aberrations stay small.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

| position | focal length | object distance | d6 | d10 |
|---|---|---|---|---|
| 1 | 600 | infinity | 294.2 | 154.1558 |
| 2 | 509.7 | 9510.64 | 336 | 112.3677 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 751.56 | 16 | 1.43387 / 95.2 | element 1 |
| 2 | -241.19 | 0.5 | air |  |
| 3 | -246.4 | 5 | 1.8061 / 40.9 | element 2 |
| 4 | -517.34 | 0.5 | air |  |
| 5 | 270.97 | 12 | 1.43387 / 95.2 | element 3 |
| 6 | -3511.86 | d6 | air |  |
| 7 | 106.09 | 4 | 1.72342 / 38 | element 4 |
| 8 | 463.13 | 0.5 | air |  |
| 9 | 399.18 | 2.5 | 1.6935 / 53.3 | element 5 |
| 10 | 67.67 | d10 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 600 | mm | 2.4 | printed | Example 3, table 5 in text.md |
| f_2 | focal length | position 2 | 509.7 | mm | 2.04 | printed | Example 3, table 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The second position is the closest setting, 10 m from the image plane. The object distance here is
  counted from surface 1.
- The image plane stays at the same place from the front lens within 0.02 mm at both settings. The
  patent does not print its distance.
- The diaphragm stands in front of the rear group. Its exact place is not printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
