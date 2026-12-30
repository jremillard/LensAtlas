# Zoom lens, 9 elements, 26.527 to 53.93 mm, f/3.97 to 5.76

- lens: US5721642A/embodiment-15
- source: US5721642A
- example: Embodiment 15 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 6
- object: finite
- focal_length_mm: 26.527 to 53.93
- f_number: 3.97 to 5.76
- half_field_deg: 38.16 to 21.455
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens". It has 9 elements with spherical
surfaces only. The focal length is 26.527 to 53.93 mm at f/3.97 to 5.76, with a half field of 38.16
to 21.455 degrees. The table gives 6 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image.

| position | focal length | object distance | F-number | half field (deg) | d6 | d12 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 29.02 | infinity | 3.97 | 38.16 | 23.69493 | 6.76153 | 38.57567 |
| 2 | 40.309 | infinity | 4.88 | 28.005 | 9.80393 | 6.89333 | 47.78906 |
| 3 | 53.93 | infinity | 5.76 | 21.455 | 0.99703 | 5.20253 | 58.67398 |
| 4 | 26.527 | 390.0679 | not given | not given | 27.83455 | 2.62191 | 38.57568 |
| 5 | 36.245 | 394.6137 | not given | not given | 13.84173 | 2.85553 | 47.78908 |
| 6 | 47.075 | 394.2265 | not given | not given | 5.19807 | 1.00149 | 58.67402 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 37.2114 | 1.5 | 1.67025 / 57.5 | element 1 |
| 2 | 17.5647 | 9 | air |  |
| 3 | 219.3762 | 1.5 | 1.76684 / 46.8 | element 2 |
| 4 | 23.9348 | 1.5 | air |  |
| 5 | 23.203 | 3.9 | 1.7495 / 35.2 | element 3 |
| 6 | 85.5901 | d6 | air |  |
| 7 | 35.699 | 3.8 | 1.64 / 60 | element 4 |
| 8 | -57.4167 | 1 | 1.80518 / 25.5 | element 5 |
| 9 | -86.7285 | 1 | air |  |
| 10 | 27.4452 | 1.5 | 1.79504 / 28.6 | element 6 |
| 11 | 19.8264 | 2 | air |  |
| 12 | infinity | d12 | air | stop |
| 13 | 17.9894 | 3.5 | 1.7495 / 35.2 | element 7 |
| 14 | -51.6005 | 1 | air |  |
| 15 | -28.8329 | 4.8 | 1.79504 / 28.6 | element 8 |
| 16 | 18.9279 | 1.3 | air |  |
| 17 | -69.9586 | 3.6 | 1.56883 / 56.1 | element 9 |
| 18 | -17.4637 | d18 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29.02 | mm | 0.116 | printed | Embodiment 15 in text.md |
| f_3 | focal length | position 3 | 53.93 | mm | 0.216 | printed | Embodiment 15 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The radius of surface 5 is printed as "23.203.0". Used here: 23.2030.
- The focal length of position 2 is printed as 35.00. The table gives 40.31, and the printed field
  56.01 degrees fits that too, so the printed number is not used. The near position of the same
  table fits.
- The near positions: the patent prints the distance from the object to the image plane. The object
  distance from surface 1 is calculated from it. The traced image then falls on the same plane as at
  infinity.
- The table was read by an AI from the text of the patent and traced before it was taken.
