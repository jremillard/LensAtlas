# Laser disc objective, 3 elements, 1 mm

- lens: US4531815A/embodiment-4
- source: US4531815A
- example: Embodiment 4 in text.md
- type: laser disc objective
- elements: 3
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- numerical_aperture: 0.5
- wavelength_um: 0.78
- reading: AI

## Description

A laser disc objective by Nippon Kogaku K. K. from the patent "Objective lens". It has 3 elements
with spherical surfaces only. The focal length is 1 mm, with a numerical aperture of 0.5.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The index is at 0.78 um. The Abbe number is that of the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: 2 × focal length × numerical aperture = 1. The patent prints the
  numerical aperture, 0.5, and no F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.7094 | 0.2306 | 1.7928 / 39.59 | element 1 |
| 2 | infinity | 0.1537 | air |  |
| 3 | -1.1305 | 0.1537 | 1.7928 / 39.59 | element 2 |
| 4 | -1.6397 | 0.0205 | air |  |
| 5 | 0.9651 | 0.2562 | 1.7928 / 39.59 | element 3 |
| 6 | infinity | 0.7328892 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The index of the second element is printed as 1.7298. All other elements have the same glass with
  1.7928, and with 1.7928 the printed focal length, f/f_2, f_3/f and working distance follow to four
  digits: two digits are exchanged.
- The working distance w = 0.526 and the cover glass t (index 1.4855) stand behind the last surface.
- The table was read by an AI from the text of the patent and traced before it was taken.
