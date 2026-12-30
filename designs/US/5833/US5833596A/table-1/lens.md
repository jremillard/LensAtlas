# Infrared endoscope that shows heat, 3 to 5 µm, 68 degrees

- lens: US5833596A/table-1
- source: US5833596A
- example: Table I, in text.md
- type: endoscope objective
- elements: 36
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- half_field_deg: 34
- wavelength_um: 5.0
- reading: AI

## Description

A rigid endoscope that sees heat instead of light, for finding warm or cold tissue in surgery. All
lenses are germanium: a wide-angle objective, three relays with thick rods, and a coupling lens that
sends the picture to an infrared camera. The front window is sapphire.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 5 µm, from published data for the named materials: germanium 4.0159,
  sapphire 1.6239. The patent prints none.

## System

- Object at a distance of 50 from surface 1.
- Stop: 0.1 behind surface 23, the middle of the space.
- Numerical aperture at the object 0.0167.
- Field: object heights up to 36.01.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.25 | 1.6239 | sapphire |
| 2 | infinity | 0.2 | air |  |
| 3 | 57.58571 | 0.3987758 | 4.0159 | germanium |
| 4 | 9.425214 | 0.5789028 | air |  |
| 5 | 88.87686 | 7.627548 | 4.0159 | germanium |
| 6 | -15.36183 | 3.957111 | air |  |
| 7 | 38.17246 | 1.559314 | 4.0159 | germanium |
| 8 | 47.898 | 0.3581245 | air |  |
| 9 | 146.2148 | 2.402521 | 4.0159 | germanium |
| 10 | 15.72048 | 0.4595021 | air |  |
| 11 | -13.73784 | 0.3845466 | 4.0159 | germanium |
| 12 | -6.854572 | 2.022597 | air |  |
| 13 | 855.4531 | 2.067545 | 4.0159 | germanium |
| 14 | -21.05445 | 0.07877675 | air |  |
| 15 | 6793.881 | 10.0609 | 4.0159 | germanium |
| 16 | infinity | 12.2791 | 4.0159 | germanium |
| 17 | -21.67682 | 0.2 | air |  |
| 18 | 55.27044 | 1.082979 | 4.0159 | germanium |
| 19 | 21.05387 | 1.347465 | air |  |
| 20 | infinity | 45 | 4.0159 | germanium |
| 21 | infinity | 0 | air |  |
| 22 | infinity | 2 | 4.0159 | germanium |
| 23 | -50.7869 | 0.2 | air |  |
| 24 | 50.7869 | 2 | 4.0159 | germanium |
| 25 | infinity | 0 | air |  |
| 26 | infinity | 45 | 4.0159 | germanium |
| 27 | infinity | 1.347465 | air |  |
| 28 | -21.05387 | 1.082979 | 4.0159 | germanium |
| 29 | -55.27044 | 0.2 | air |  |
| 30 | 21.67682 | 12.2791 | 4.0159 | germanium |
| 31 | infinity | 12.2791 | 4.0159 | germanium |
| 32 | -21.67682 | 0.2 | air |  |
| 33 | 55.27044 | 1.082979 | 4.0159 | germanium |
| 34 | 21.05387 | 1.347465 | air |  |
| 35 | infinity | 45 | 4.0159 | germanium |
| 36 | infinity | 0 | air |  |
| 37 | infinity | 2 | 4.0159 | germanium |
| 38 | -50.7869 | 0.2 | air |  |
| 39 | 50.7869 | 2 | 4.0159 | germanium |
| 40 | infinity | 0 | air |  |
| 41 | infinity | 45 | 4.0159 | germanium |
| 42 | infinity | 1.347465 | air |  |
| 43 | -21.05387 | 1.082979 | 4.0159 | germanium |
| 44 | -55.27044 | 0.2 | air |  |
| 45 | 21.67682 | 12.2791 | 4.0159 | germanium |
| 46 | infinity | 12.2791 | 4.0159 | germanium |
| 47 | -21.67682 | 0.2 | air |  |
| 48 | 55.27044 | 1.082979 | 4.0159 | germanium |
| 49 | 21.05387 | 1.347465 | air |  |
| 50 | infinity | 45 | 4.0159 | germanium |
| 51 | infinity | 0 | air |  |
| 52 | infinity | 2 | 4.0159 | germanium |
| 53 | -50.7869 | 0.2 | air |  |
| 54 | 50.7869 | 2 | 4.0159 | germanium |
| 55 | infinity | 0 | air |  |
| 56 | infinity | 45 | 4.0159 | germanium |
| 57 | infinity | 1.347465 | air |  |
| 58 | -21.05387 | 1.082979 | 4.0159 | germanium |
| 59 | -55.27044 | 0.2 | air |  |
| 60 | 21.67682 | 5 | 4.0159 | germanium |
| 61 | 53.0202 | 7.190098 | 4.0159 | germanium |
| 62 | -1181.617 | 20 | 4.0159 | germanium |
| 63 | 100 | 4 | air |  |
| 64 | 220.3955 | 35.78447 | 4.0159 | germanium |
| 65 | -65.86031 | 4 | air |  |
| 66 | 39.62417 | 2 | 4.0159 | germanium |
| 67 | 59.62065 | 50 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | image distance |  | 50 | mm | 3 | printed | Table I, surface 67 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text prints a working F-number of 5.72. With the calculated magnification of 0.191 this is a
  numerical aperture of 0.0167 at the object.
- The paraxial image is 52.8 behind the last surface. The outer rays cross the axis earlier, at 49
  to 51 mm, so the best focus is about 51. Printed is 50, for the best picture at 5 µm.
- The stop lies between the two middle lenses of a relay. The text says that the relay is symmetric
  about it. It is put into the first relay here.
- The printed track length of 461.73 mm is that of the endoscope without the camera; the distances
  of the table add up to 520.16 from surface 1.
- The table was read by an AI from the text of the patent and traced before it was taken.
