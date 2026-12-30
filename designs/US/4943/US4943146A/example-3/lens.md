# Photographic lens, 6 elements, 1 mm, f/3.5

- lens: US4943146A/example-3
- source: US4943146A
- example: Example 3 in text.md
- type: photographic lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1
- f_number: 3.5
- magnification: -0.168
- wavelength_um: 0.5461
- reading: AI

## Description

A photographic lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Reading lens system". It
has 6 elements with spherical surfaces only. The focal length is 1 mm at f/3.5.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 546.1 nm.

## System

- Object at a distance of 6.478703 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the last thickness is calculated, the paraxial image of the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.601 | 0.08 | 1.7762 / 49.3 | element 1 |
| 2 | 1.58 | 0.002 | air |  |
| 3 | 0.324 | 0.09 | 1.7762 / 49.3 | element 2 |
| 4 | 0.528 | 0.035 | 1.76859 / 26.3 | element 3 |
| 5 | 0.231 | 0.305 | air |  |
| 6 | -0.263 | 0.035 | 1.76859 / 26.3 | element 4 |
| 7 | -0.528 | 0.068 | 1.7762 / 49.3 | element 5 |
| 8 | -0.345 | 0.002 | air |  |
| 9 | -35.258 | 0.083 | 1.7762 / 49.3 | element 6 |
| 10 | -0.724 | 0.704 | air |  |
| 11 | infinity | 0.015 | 1.51825 / 63.9 | filter or cover plate |
| 12 | infinity | 0.007907442 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Example 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text speaks of a half viewing angle of about 20 degrees for these lenses. No number is printed
  for this example.
- The patent prints the magnification -0.168 but no object distance. The object distance and the
  last thickness are calculated from it.
- The table was read by an AI from the text of the patent and traced before it was taken.
