# Zoom lens, 9 elements, 1 to 1.022 mm, f/2.05 to 2.23

- lens: US10268026B2/example-2
- source: US10268026B2
- example: Example 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 1 to 1.022
- f_number: 2.05 to 2.23
- half_field_deg: 38.62
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Optical system, optical apparatus and method for
manufacturing the optical system". It has 9 elements and 2 aspheric surfaces. The focal length is 1
to 1.022 mm at f/2.05 to 2.23, with a half field of 38.62 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 0.783.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | object distance | d7 | d16 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 2.0506 | 38.624 | infinity | 0.5707 | 0.2796 | 0.6777 |
| 2 | 0.9837 | 2.0506 | not given | 27.086 | 0.5707 | 0.1939 | 0.7634 |
| 3 | 1.0222 | 2.23 | not given | 5.407 | 0.4133 | 0.1622 | 0.9525 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.1683 | 0.0865 | 1.6516 / 58.57 | element 1 |
| 2 | 0.6037 | 0.4696 | air | asphere |
| 3 | -1.7338 | 0.0703 | 1.6516 / 58.57 | element 2 |
| 4 | -2.5052 | 0.0054 | air |  |
| 5 | 2.5066 | 0.1196 | 1.91082 / 35.25 | element 3 |
| 6 | -51.3167 | 0.2432 | air |  |
| 7 | infinity | d7 | air |  |
| 8 | infinity | 0.0054 | air | stop |
| 9 | 0.9353 | 0.2267 | 1.49782 / 82.57 | element 4 |
| 10 | -2.6799 | 0.03 | air |  |
| 11 | 1.3064 | 0.1581 | 1.816 / 46.59 | element 5 |
| 12 | -2.7803 | 0.0541 | 1.6398 / 34.55 | element 6 |
| 13 | 0.9475 | 0.2049 | air |  |
| 14 | -1.1175 | 0.1622 | 1.74077 / 27.74 | element 7 |
| 15 | 3.0862 | 0.1173 | 1.85135 / 40.1 | element 8 |
| 16 | -1.9644 | d16 | air | asphere |
| 17 | 3.4543 | 0.1301 | 1.618 / 63.34 | element 9 |
| 18 | -8.5882 | d18 | air |  |
| 19 | infinity | 0.0859 | 1.5168 / 64.2 |  |
| 20 | infinity | 0.0541 | air |  |
| 21 | infinity | 0.0378 | 1.5168 / 64.2 |  |
| 22 | infinity | 0.0378 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.2541 | -3.1095E-02 | -3.1108E-01 | 7.8697E-01 | -2.7179E+00 |
| 16 | 0 | 3.8533E-01 | 6.7573E-01 | 1.5412E-01 | 2.8386E+00 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 38.624 deg, position 1 | 0.783 | mm | 0.0157 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 0.9837 | mm | 0.006 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 1.0222 | mm | 0.006 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  distance to the image, aspheric terms, stop, object distance.
- Positions 2 and 3 are close focus: their object distances (from surface 1) are not printed and
  were calculated so that the image falls at BF 0.0378; the printed ω there is the object height and
  the printed FNO the object-side numerical aperture.
- Field: the patent prints this height for every position. The table has the angle for the distant
  object only, for the near ones the patent prints the height of the object there.
