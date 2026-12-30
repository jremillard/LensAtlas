# Zoom lens for a television endoscope, 22.636 to 42.793 mm, f/4.9 to 9.3

- lens: US5444574A/embodiment-1
- source: US5444574A
- example: Embodiment 1 (text part 55) in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 22.636 to 42.793
- f_number: 4.9 to 9.3
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Electronic image pickup apparatus equipped
with means for eliminating moire". It has 10 elements with spherical surfaces only. The focal length
is 22.636 to 42.793 mm at f/4.9 to 9.3. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

| position | focal length | object distance | F-number | d8 | d11 | d16 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 22.636 | 1000 | 4.9 | 5.134 | 7.527 | 2.171 | 14.09885 |
| 2 | 42.793 | 1000 | 9.3 | 7.703 | 1.251 | 5.879 | 13.72724 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.484 | air | stop |
| 2 | infinity | 0.8 | 1.51633 / 64.15 | element 1 |
| 3 | infinity | 2.8 | air |  |
| 4 | infinity | 1 | 1.51633 / 64.15 | element 2 |
| 5 | infinity | 3.1 | air |  |
| 6 | 13.71 | 1.37 | 1.72 / 50.25 | element 3 |
| 7 | -13.71 | 1 | 1.78472 / 25.71 | element 4 |
| 8 | infinity | d8 | air |  |
| 9 | -6.812 | 1.5 | 1.84666 / 23.78 | element 5 |
| 10 | -3.705 | 0.8 | 1.62374 / 47.1 | element 6 |
| 11 | 8.719 | d11 | air |  |
| 12 | 18.929 | 2.76 | 1.62041 / 60.06 | element 7 |
| 13 | -13.442 | 0.2 | air |  |
| 14 | 9.197 | 4.71 | 1.51633 / 64.15 | element 8 |
| 15 | -9.197 | 0.8 | 1.85026 / 32.28 | element 9 |
| 16 | 23.081 | d16 | air |  |
| 17 | infinity | 1 | 1.51633 / 64.15 | element 10 |
| 18 | infinity | d18 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 22.636 | mm | 0.0905 | printed | Embodiment 1 (text part 55) in text.md |
| f_2 | focal length | position 2 | 42.793 | mm | 0.171 | printed | Embodiment 1 (text part 55) in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 5 carries an optical low-pass filter, a very flat cone or a similar shape that blurs the
  finest details on purpose (five sets of coefficients in the text). It is left out here: the
  surface is taken as a plane, as printed in the table.
- The object distance is printed as 1000 mm. The image then moves by 0.37 mm between the two
  positions; at 800 mm it would stand still.
- The table was read by an AI from the text of the patent and traced before it was taken.
