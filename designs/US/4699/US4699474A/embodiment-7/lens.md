# Zoom lens, 15 elements, 11.7 to 70 mm, f/1.4

- lens: US4699474A/embodiment-7
- source: US4699474A
- example: Embodiment 7 in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 11.7 to 70
- f_number: 1.4
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Compact zoom lens". It has 15 elements with
spherical surfaces only. The focal length is 11.7 to 70 mm at f/1.4. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: 2.105 behind surface 16, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | d5 | d10 | d12 | d28 |
|---|---|---|---|---|---|
| 1 | 11.7 | 1.102 | 26.295 | 4.838 | 18.0047 |
| 2 | 27.97 | 16.661 | 7.823 | 7.752 | 18.00473 |
| 3 | 70 | 26.364 | 4.649 | 1.223 | 18.00546 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 95.969 | 2 | 1.80518 / 25.5 | element 1 |
| 2 | 42.137 | 9.5 | 1.58913 / 61.3 | element 2 |
| 3 | -236.278 | 0.2 | air |  |
| 4 | 36.43 | 7.24 | 1.62041 / 60.3 | element 3 |
| 5 | 153.403 | d5 | air |  |
| 6 | 130.783 | 0.9 | 1.6968 / 55.5 | element 4 |
| 7 | 14.512 | 4.3 | air |  |
| 8 | -24.715 | 0.8 | 1.713 / 53.9 | element 5 |
| 9 | 18.148 | 3.15 | 1.80518 / 25.5 | element 6 |
| 10 | 708.241 | d10 | air |  |
| 11 | -19.249 | 0.95 | 1.5168 / 64.2 | element 7 |
| 12 | -87.813 | d12 | air |  |
| 13 | -89.944 | 2.7 | 1.6968 / 55.5 | element 8 |
| 14 | -26.622 | 0.2 | air |  |
| 15 | 80.9 | 2.55 | 1.5168 / 64.2 | element 9 |
| 16 | -93.8 | 4.21 | air |  |
| 17 | 20.849 | 4.35 | 1.5168 / 64.2 | element 10 |
| 18 | -525.358 | 0.3 | air |  |
| 19 | 43.451 | 2.3 | 1.5168 / 64.2 | element 11 |
| 20 | 97.437 | 1.55 | air |  |
| 21 | -52.369 | 1.1 | 1.84666 / 23.8 | element 12 |
| 22 | 860.979 | 10.1 | air |  |
| 23 | -629.382 | 1.03 | 1.80518 / 25.5 | element 13 |
| 24 | 20.264 | 2.95 | air |  |
| 25 | 48.438 | 2.8 | 1.6968 / 55.5 | element 14 |
| 26 | -27.94 | 0.15 | air |  |
| 27 | 18.516 | 2.23 | 1.6968 / 55.5 | element 15 |
| 28 | 41.719 | d28 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 11.7 | mm | 0.0468 | printed | Embodiment 7 in text.md |
| f_2 | focal length | position 2 | 27.97 | mm | 0.112 | printed | Embodiment 7 in text.md |
| f_3 | focal length | position 3 | 70 | mm | 0.28 | printed | Embodiment 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text says that it is between the fourth and the fifth lens unit, which is between
  surfaces 16 and 17, without a distance. The middle of the space is taken.
- The patent draws its curves with a glass plate of 6 mm (index 1.51680) in front of the image. It
  is not in the table and is left out.
- Misprint: the text prints the radius -2.940 for surface 26; a digit is lost. With -27.94 the three
  focal lengths come out as printed (within 0.004 %) and the image stays in one place.
- The table was read by an AI from the text of the patent and traced before it was taken.
