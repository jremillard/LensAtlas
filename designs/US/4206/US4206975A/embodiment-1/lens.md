# Reproduction lens, 6 elements, 1 mm, f/2.8

- lens: US4206975A/embodiment-1
- source: US4206975A
- example: Embodiment 1, in text.md
- type: reproduction lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1
- f_number: 2.8
- half_field_deg: 31.5
- wavelength_um: 0.5876
- reading: program
- magnification: 0.112

## Description

A reproduction lens by Olympus Optical Co., Ltd. from the patent "Retrofocus type wide-angle lens
system". It has 6 elements with spherical surfaces only. The focal length is 1 mm at f/2.8, with a
half field of 31.5 degrees, at a magnification of 0.112.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 0 from surface 1.
- Stop: not given in the text. Use surface 3. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 31.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.3173 | 1.52287 / 59.9 | cover glass of the object, r0 in the patent |
| 2 | infinity | 8.7347 | air | r0' in the patent |
| 3 | 2.4516 | 0.1695 | 1.51633 / 64.15 | element 1 |
| 4 | 0.8349 | 0.4442 | air |  |
| 5 | 0.7325 | 0.253 | 1.72 / 43.7 | element 2 |
| 6 | -3.7637 | 0.1461 | air |  |
| 7 | -0.4965 | 0.0534 | 1.74077 / 27.79 | element 3 |
| 8 | 1.6977 | 0.0284 | air |  |
| 9 | -3.1462 | 0.1536 | 1.755 / 52.33 | element 4 |
| 10 | -0.5251 | 0.0326 | air |  |
| 11 | 4.7802 | 0.1144 | 1.755 / 52.33 | element 5 |
| 12 | -1.5031 | 0.0776 | air |  |
| 13 | 1.9016 | 0.0868 | 1.53172 / 48.9 | element 6 |
| 14 | 1.2542 | 0.8849 | air |  |
| 15 | infinity | 0.0668 | 1.51633 / 64.15 |  |
| 16 | infinity | 0 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 1 in text.md |
| f_element1 | focal length of element 1 in air |  | -2.543 | mm | 0.0203 | printed | lens table of Embodiment 1 in text.md |
| m | magnification, absolute value, object at the given distance |  | 0.112 |  | 0.00112 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Field: the text gives a full angle of about 63 degrees for the lenses of this invention, not for
  this table alone.
- Surfaces 1 and 2 are the glass plate r0, r0' in front of the object, and surfaces 15 and 16 the
  one in front of the sensor. The object touches the first plate and the image the back of the
  second: with these distances the printed magnification follows.
