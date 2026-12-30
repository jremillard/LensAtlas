# Copying lens, 5 elements, 82.939 to 88.534 mm, f/8

- lens: US4735496A/example-5
- source: US4735496A
- example: Example 5 in text.md
- type: copying lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 82.939 to 88.534
- f_number: 8
- wavelength_um: 0.5876
- reading: AI

## Description

A copying lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Five-element copying zoom
lens system". It has 5 elements with spherical surfaces only. The focal length is 82.939 to 88.534
mm at f/8. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

| position | focal length | object distance | d2 | d8 | d10 |
|---|---|---|---|---|---|
| 1 | 88.534 | 165.2845 | 2 | 2.222 | 164.8458 |
| 2 | 82.939 | 206.486652 | 4.909 | 5.453 | 117.5036 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -46.804 | 1.8 | 1.64769 / 33.8 | element 1 |
| 2 | -99.643 | d2 | air |  |
| 3 | 17.387 | 5.742 | 1.726 / 53.6 | element 2 |
| 4 | 14.815 | 4.163 | air |  |
| 5 | 39.466 | 2.655 | 1.618 / 63.4 | element 3 |
| 6 | -39.466 | 4.163 | air |  |
| 7 | -14.815 | 5.742 | 1.726 / 53.6 | element 4 |
| 8 | -17.387 | d8 | air |  |
| 9 | 99.643 | 1.8 | 1.64769 / 33.8 | element 5 |
| 10 | 46.804 | d10 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 88.534 | mm | 0.354 | printed | Example 5 in text.md |
| f1 | focal length of elements 1 and 5 |  | -137.139166 | mm | 0.3 | printed | Example 5 in text.md |
| f3 | focal length of element 3 |  | 32.226376 | mm | 0.1 | printed | Example 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the object distance nowhere. It says that the distance from object to image
  stays the same, and draws the lens at a magnification of -1. Position 1 is taken there, which
  gives 360.42 from object to image; for position 2 the object distance that gives the same length
  was calculated (magnification -0.602).
- F-number: as for the other examples of the patent.
- The table was read by an AI from the text of the patent and traced before it was taken.
