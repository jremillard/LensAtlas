# Camera lens, 13 elements, 276.48 to 293.88 mm, f/2.9

- lens: US5646779A/embodiment-4
- source: US5646779A
- example: Embodiment 4 in text.md
- type: camera lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 276.48 to 293.88
- f_number: 2.9
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Nikon Corporation from the patent "Optical system capable of correcting image
position". It has 13 elements with spherical surfaces only. The focal length is 276.48 to 293.88 mm
at f/2.9. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 17.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

| position | focal length | object distance | F-number | d11 | d16 | d26 |
|---|---|---|---|---|---|---|
| 1 | 293.88 | infinity | 2.9 | 28.0386 | 19.6015 | 72.995 |
| 2 | 276.48 | 2200.365 | not given | 39.02 | 8.6201 | 72.995 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 4 | 1.5168 / 64.1 | element 1 |
| 2 | infinity | 0.6 | air |  |
| 3 | 148.775 | 11 | 1.49782 / 82.52 | element 2 |
| 4 | 1291.7928 | 0.3 | air |  |
| 5 | 142.0522 | 15 | 1.49782 / 82.52 | element 3 |
| 6 | -376.6713 | 6 | air |  |
| 7 | -318.971 | 5 | 1.79631 / 40.9 | element 4 |
| 8 | 755.2599 | 38 | air |  |
| 9 | 100.0747 | 3.5 | 1.77279 / 49.45 | element 5 |
| 10 | 53.625 | 16 | 1.49782 / 82.52 | element 6 |
| 11 | -1263.6268 | d11 | air |  |
| 12 | -175.4746 | 2.7 | 1.58913 / 61.09 | element 7 |
| 13 | 80.9192 | 4.2 | air |  |
| 14 | -173.2581 | 7 | 1.72342 / 37.9 | element 8 |
| 15 | -42.2 | 2.8 | 1.5168 / 64.1 | element 9 |
| 16 | 73.7941 | d16 | air |  |
| 17 | infinity | 2 | air | stop |
| 18 | 191.0046 | 5.8 | 1.5186 / 69.98 | element 10 |
| 19 | -86.5325 | 3.1 | air |  |
| 20 | -42.7962 | 4 | 1.80384 / 33.89 | element 11 |
| 21 | -63.3964 | 7.1 | air |  |
| 22 | -163.9633 | 6.7 | 1.4645 / 65.77 | element 12 |
| 23 | -51.3067 | 6.5 | air |  |
| 24 | infinity | 25.7 | air |  |
| 25 | infinity | 2 | 1.5168 / 64.1 | element 13 |
| 26 | infinity | d26 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf_1 | paraxial focus from the last surface of the table | position 1 | 72.995 | mm | 0.1 | printed | Embodiment 4 in text.md |
| bf_2 | paraxial image distance from the last surface | position 2 | 72.995 | mm | 0.1 | printed | Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The near position is the closest distance, 2.5 m from object to image. The image then stays in
  place to 0.002 mm.
- The patent prints no focal length for this embodiment; it follows from the table.
- The patent text prints radius 18 as 1.0046: digits are lost. With 191.0046 the image lies within
  0.001 mm of the printed distance of 72.995 mm, both for an object at infinity and at 2.5 m, and
  the power of the third group is 0.0090 as printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
