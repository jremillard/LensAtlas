# Zoom lens, 23 elements, 9.5 to 185.25 mm, f/2 to 2.85

- lens: US6965481B2/embodiment-5
- source: US6965481B2
- example: Embodiment 5 in text.md
- type: zoom lens
- elements: 23
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 9.5 to 185.25
- f_number: 2 to 2.85
- half_field_deg: 30.05 to 1.7
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and photographing system". It has
23 elements with spherical surfaces only. The focal length is 9.5 to 185.25 mm at f/2 to 2.85, with
a half field of 30.05 to 1.7 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 19.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d15 | d18 | d41 |
|---|---|---|---|---|---|---|---|
| 1 | 9.5 | 2 | 30.05 | 1.08 | 53.75 | 5.1 | 8.894185 |
| 2 | 38 | not given | not given | 36.03 | 13.79 | 10.11 | 8.893445 |
| 3 | 185.25 | 2.85 | 1.7 | 52.46 | 6.32 | 1.15 | 8.867183 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 622.723 | 2.2 | 1.76168 / 27.5 | element 1 |
| 2 | 77.855 | 12.34 | 1.48915 / 70.2 | element 2 |
| 3 | -323.998 | 7.78 | air |  |
| 4 | 86.923 | 8.56 | 1.62032 / 63.4 | element 3 |
| 5 | -1529.464 | 0.15 | air |  |
| 6 | 64.688 | 6.06 | 1.73234 / 54.7 | element 4 |
| 7 | 134.784 | d7 | air |  |
| 8 | 111.445 | 0.8 | 1.88814 / 40.8 | element 5 |
| 9 | 16.812 | 4.65 | air |  |
| 10 | -47.842 | 0.7 | 1.82017 / 46.6 | element 6 |
| 11 | 33.779 | 2.24 | air |  |
| 12 | 28.944 | 5.2 | 1.81264 / 25.4 | element 7 |
| 13 | -29.192 | 0.54 | air |  |
| 14 | -24.664 | 0.7 | 1.79196 / 47.4 | element 8 |
| 15 | 132.572 | d15 | air |  |
| 16 | -28.806 | 0.75 | 1.74679 / 49.3 | element 9 |
| 17 | 37.218 | 3.81 | 1.85501 / 23.9 | element 10 |
| 18 | 449.023 | d18 | air |  |
| 19 | infinity | 1.4 | air | stop |
| 20 | -285.753 | 4.45 | 1.66152 / 50.9 | element 11 |
| 21 | -27.952 | 0.2 | air |  |
| 22 | 64.233 | 7.14 | 1.48915 / 70.2 | element 12 |
| 23 | -25.959 | 1.2 | 1.83932 / 37.2 | element 13 |
| 24 | -72.322 | 30 | air |  |
| 25 | 47.982 | 5.34 | 1.48915 / 70.2 | element 14 |
| 26 | -125.57 | 2.5 | air |  |
| 27 | -96.426 | 1.2 | 1.69979 / 55.5 | element 15 |
| 28 | 191.57 | 5 | air |  |
| 29 | -122.237 | 1.2 | 1.88815 / 40.8 | element 16 |
| 30 | 1090.682 | 5.32 | 1.48915 / 70.2 | element 17 |
| 31 | -30.494 | 0.15 | air |  |
| 32 | 106.004 | 1.2 | 1.80642 / 35 | element 18 |
| 33 | 34.262 | 2.67 | air |  |
| 34 | 47.028 | 8.44 | 1.50349 / 56.4 | element 19 |
| 35 | -20.185 | 1.2 | 1.88815 / 40.8 | element 20 |
| 36 | -76.91 | 2.56 | air |  |
| 37 | 90.553 | 4.83 | 1.66152 / 50.9 | element 21 |
| 38 | -49.369 | 4 | air |  |
| 39 | infinity | 30 | 1.60718 / 38 | element 22 |
| 40 | infinity | 16.2 | 1.51825 / 64.2 | element 23 |
| 41 | infinity | d41 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9.5 | mm | 0.038 | printed | Embodiment 5 in text.md |
| f_2 | focal length | position 2 | 38 | mm | 0.152 | printed | Embodiment 5 in text.md |
| f_3 | focal length | position 3 | 185.25 | mm | 0.741 | printed | Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- n16 is printed as 1.66815 / 40.8 and was read as 1.88815 / 40.8, the same glass as n5 and n20:
  only then do the focal lengths follow.
- r6 is printed as 64.658 and was read as 64.688, as in embodiment 4, which has the same front
  groups: with this the focal lengths agree to 0.02 % at all positions.
- Index: the indices are those of known glasses at the e line (546.1 nm), for example 1.76168 / 27.5
  is the glass with 1.75520 at the d line, although the patent speaks of the d line. The file keeps
  the d line, as the patent says.
- The patent also prints a range extender that is put into the longest air space behind the stop and
  doubles the focal length. It is not in this file.
- The table was read by an AI from the text of the patent and traced before it was taken.
