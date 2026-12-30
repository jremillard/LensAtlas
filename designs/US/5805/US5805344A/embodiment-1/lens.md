# Lithography lens for 248 nm, NA 0.56

- lens: US5805344A/embodiment-1
- source: US5805344A
- example: First embodiment, in text.md
- type: lithography, lenses
- elements: 21
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- magnification: 0.25
- numerical_aperture: 0.56
- wavelength_um: 0.2484
- reading: AI

## Description

A four times reducing lens for wafer steppers and scanners, by Nikon. Five or six groups of lenses,
all of fused silica.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The material column gives the index at 248.4 nm, the wavelength of the patent.

## System

- Object at a distance of 107.954 from surface 1.
- Stop: not given in the text. Use surface 31. No expected value depends on it.
- Numerical aperture at the object 0.14.
- Field: image heights up to 11.7.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -617.88 | 30.375 | 1.5084 |  |
| 2 | -207.0893 | 0.934 | air |  |
| 3 | 201.9739 | 68.636 | 1.5084 |  |
| 4 | -416.6217 | 0.865 | air |  |
| 5 | 460.0439 | 7.061 | 1.5084 |  |
| 6 | 179.6999 | 15.608 | air |  |
| 7 | -373.0162 | 6.952 | 1.5084 |  |
| 8 | 249.496 | 30.983 | air |  |
| 9 | -2591.2236 | 11.541 | 1.5084 |  |
| 10 | 229.2357 | 33.165 | air |  |
| 11 | -82.3025 | 11.524 | 1.5084 |  |
| 12 | 569.8191 | 9.159 | air |  |
| 13 | 5523.6251 | 36.703 | 1.5084 |  |
| 14 | -156.82 | 0.889 | air |  |
| 15 | 610.3354 | 41.168 | 1.5084 |  |
| 16 | -221.8862 | 0.883 | air |  |
| 17 | 528.5938 | 26.903 | 1.5084 |  |
| 18 | -570.2004 | 0.883 | air |  |
| 19 | 423.5775 | 21.883 | 1.5084 |  |
| 20 | -1396.2999 | 0.883 | air |  |
| 21 | 203.9075 | 22.715 | 1.5084 |  |
| 22 | 835.4548 | 67.972 | air |  |
| 23 | -735.899 | 8.386 | 1.5084 |  |
| 24 | 104.6386 | 23.616 | air |  |
| 25 | -184.6683 | 11.034 | 1.5084 |  |
| 26 | 288.7053 | 58.171 | air |  |
| 27 | -74.5663 | 11.343 | 1.5084 |  |
| 28 | 2318.9745 | 11.371 | air |  |
| 29 | -283.4504 | 22.211 | 1.5084 |  |
| 30 | -142.5176 | 1.323 | air |  |
| 31 | -5670.469 | 39.484 | 1.5084 |  |
| 32 | -146.6908 | 0.883 | air |  |
| 33 | 654.7531 | 37.168 | 1.5084 |  |
| 34 | -347.7071 | 0.883 | air |  |
| 35 | 254.9142 | 31.6 | 1.5084 |  |
| 36 | 2133.198 | 0.883 | air |  |
| 37 | 164.8042 | 27.885 | 1.5084 |  |
| 38 | 349.3775 | 0.884 | air |  |
| 39 | 108.9816 | 73.045 | 1.5084 |  |
| 40 | 75.6698 | 54.069 | air |  |
| 41 | 46.2841 | 16.956 | 1.5084 |  |
| 42 | 99.3161 | 13.169 | air |  |

The number in the material column is the index at 248.4 nm.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification, absolute value |  | 0.25 |  | 0.001 | printed | text |
| na_image | numerical aperture at the image | axis | 0.56 |  | 0.0056 | printed | text |
| image | paraxial image behind the last surface of the table |  | 13.169 | mm | 0.053 | printed | last thickness of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text does not say where it is. It says that the image side is telecentric. With the stop
  at surface 31 the middle rays reach the image nearly straight, so that is the best guess.
- Aperture: the numerical aperture 0.56 at the image is printed. The one at the object is this times
  the magnification.
- Field: the patent gives the diameter of the exposure area on the wafer, 23.4 mm.
- Check of the table: with the full aperture the light on the axis meets in one point with path
  differences of about 0.08 wavelength. A wrong digit would give much more.
- The table was read by an AI from the text of the patent and traced before it was taken.
