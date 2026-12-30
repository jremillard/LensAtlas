# Zoom lens, 7 elements, 39.3 to 77.2 mm, f/4.7 to 6.6

- lens: US5406344A/embodiment-1
- source: US5406344A
- example: First embodiment in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 39.3 to 77.2
- f_number: 4.7 to 6.6
- half_field_deg: 28.8 to 15.65
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus for a camera that also makes cropped "telephoto" pictures. For these, three
small air spaces change and reduce the spherical aberration. It has seven elements in two groups.
The focal length is 39.3 to 77.2 mm at f/4.7 to f/6.6.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it. The stop lies in the space d4 or
  behind it; the patent says that DT1 and DT2 are in front of and behind the aperture. Its place is
  not given in numbers.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d8 | d10 | d12 | d14 |
|---|---|---|---|---|---|---|---|---|
| 1 | 39.3 | 4.7 | 28.8 | 2.06 | 14.97 | 0.9 | 5.25 | 7.484596 |
| 2 | 55.1 | 5.6 | not given | 2.06 | 8.45 | 0.9 | 5.25 | 23.16011 |
| 3 | 77.2 | 6.6 | 15.65 | 2.06 | 3.8 | 0.9 | 5.25 | 45.08886 |
| 4 | 75.885 | not given | not given | 1.62 | 3.8 | 0.5 | 7.48 | 40.49254 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 18.64 | 2.6 | 1.713 / 53.8 | element 1 |
| 2 | 86.48 | 1.5 | air |  |
| 3 | -23.83 | 1 | 1.834 / 37.2 | element 2 |
| 4 | 34.25 | d4 | air |  |
| 5 | -140.86 | 5.3 | 1.5796 / 53.7 | element 3 |
| 6 | -18.83 | 0.2 | air |  |
| 7 | 37.73 | 2.6 | 1.5182 / 59 | element 4 |
| 8 | -37.73 | d8 | air |  |
| 9 | -148.67 | 3.1 | 1.5317 / 48.9 | element 5 |
| 10 | -20 | d10 | air |  |
| 11 | -31.4 | 1.3 | 1.7725 / 49.7 | element 6 |
| 12 | 318.05 | d12 | air |  |
| 13 | -13.34 | 1.6 | 1.7292 / 54.7 | element 7 |
| 14 | -31 | d14 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.3 | mm | 0.65 | printed | First embodiment in text.md |
| f_2 | focal length | position 2 | 55.1 | mm | 0.65 | printed | First embodiment in text.md |
| f_3 | focal length | position 3 | 77.2 | mm | 0.65 | printed | First embodiment in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The calculated focal lengths are 0.6 to 0.8 percent longer than the printed ones at all three zoom
  positions. No single digit explains it.
- Position 4 is the long end for "trimming photography" with a trimming magnification of 2: only the
  middle of the picture is used, and three air spaces are changed to make it sharper. The patent
  prints no focal length for it.
- In the table the index of the fifth lens is labeled d_d5; it is n_d5 = 1.5317.
- The table was read by an AI from the text of the patent and traced before it was taken.
