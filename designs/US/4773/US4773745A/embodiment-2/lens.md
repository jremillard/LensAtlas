# Compact wide-angle lens for large cameras, 8 elements, 100 mm, f/5.6

- lens: US4773745A/embodiment-2
- source: US4773745A
- example: Second set of data in text.md
- type: camera lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 5.6
- half_field_deg: 35
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Jos. Schneider Optische Werke Kreuznach GmbH &amp; Co. KG from the patent "Compact
wide-angle objective". It has 8 elements with spherical surfaces only. The focal length is 100 mm at
f/5.6, with a half field of 35 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 35 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 40.585 | 2.512 | 1.4645 / 65.77 | element 1 |
| 2 | 20.329 | 2.942 | air |  |
| 3 | 28.243 | 6.611 | 1.755 / 52.3 | element 2 |
| 4 | 78.065 | 4.958 | 1.6254 / 35.56 | element 3 |
| 5 | 29.234 | 6.988 | air |  |
| 6 | 48.279 | 1.983 | 1.7725 / 49.6 | element 4 |
| 7 | 61.979 | 3.303 | air |  |
| 8 | 735.997 | 19.278 | 1.618 / 63.4 | element 5 |
| 9 | -18.981 | 1.983 | 1.6668 / 33.01 | element 6 |
| 10 | -27.595 | 0.337 | air |  |
| 11 | -100.513 | 5.831 | 1.618 / 63.4 | element 7 |
| 12 | -44.952 | 2.578 | air |  |
| 13 | -27.416 | 2.512 | 1.4645 / 65.77 | element 8 |
| 14 | 158.107 | 79.98 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | Second set of data in text.md |
| bf | paraxial focus from the last surface |  | 79.98 | mm | 0.6 | printed | Second set of data in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent gives an image angle of 70 degrees at f/5.6 and of 80 degrees at f/11.
- The table was read by an AI from the text of the patent and traced before it was taken.
