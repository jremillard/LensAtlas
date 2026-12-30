# Endoscope objective, 12 elements, 1.03441 mm, f/3.9188

- lens: US12066603B2/example-6
- source: US12066603B2
- example: Example 6, in text.md
- type: endoscope objective
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 1.03441 to 1.03782
- f_number: 3.9188 to 3.8833
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: AI

## Description

An endoscope objective by OLYMPUS CORPORATION from the patent "Wide-angle optical system including
three lens units of -++ refractive powers, and image pickup apparatus using the same". It has 12
elements and four aspheric surfaces. The focal length is 1.03441 mm at f/3.9188. The second lens
unit moves to focus from a far to a near object, with the outer parts at rest. The table gives 2
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 1.14.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | object distance | d8 | d10 |
|---|---|---|---|---|---|
| 1 | 1.03441 | 3.9188 | 23 | 0.27203 | 1.2045 |
| 2 | 1.03782 | 3.8833 | 3.5 | 1.10206 | 0.37447 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.3 | 1.883 / 40.76 | element 1 |
| 2 | 1.747 | 0.6621 | air |  |
| 3 | -4.2685 | 0.3 | 1.72916 / 54.68 | element 2, asphere |
| 4 | 3.777 | 0.216 | air | asphere |
| 5 | infinity | 0.4 | 1.51633 / 64.14 | plate |
| 6 | infinity | 0.1108 | air |  |
| 7 | -17.4502 | 0.5181 | 1.92286 / 18.9 | element 3 |
| 8 | -10.3965 | d8 | air |  |
| 9 | 1.5833 | 0.4878 | 1.497 / 81.54 | element 4 |
| 10 | 1.8138 | d10 | air |  |
| 11 | 2.0822 | 0.522 | 1.78472 / 25.68 | element 5, asphere |
| 12 | 5.1997 | 0.186 | air | asphere |
| 13 | infinity | 0.1072 | air | stop |
| 14 | 2.9753 | 0.6919 | 1.497 / 81.54 | element 6 |
| 15 | -1.0647 | 0.3872 | 1.883 / 40.76 | element 7 |
| 16 | -1.7532 | 0.0524 | air |  |
| 17 | 5.0986 | 1.1895 | 1.497 / 81.54 | element 8 |
| 18 | -2.2744 | 0.2551 | 1.84666 / 23.78 | element 9 |
| 19 | 1.9563 | 0.1986 | air |  |
| 20 | 7.0637 | 1.0263 | 1.755 / 52.32 | element 10 |
| 21 | -56.6101 | 0.0943 | air |  |
| 22 | 4.0097 | 0.7954 | 1.8061 / 40.92 | element 11 |
| 23 | -134.7099 | 0.4191 | air |  |
| 24 | 5 | 1 | 1.883 / 40.76 | element 12 |
| 25 | infinity | 0.6 | 1.51633 / 64.14 | plate |
| 26 | infinity | 0.0438 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 |
|---|---|---|
| 3 | 0 | 3.5276E-02 |
| 4 | -1.0818 | 4.789E-02 |
| 11 | -1.016 | 4.6118E-02 |
| 12 | 0 | 6.2475E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1.03441 | mm | 0.00414 | printed | various data of the example in text.md |
| f_2 | focal length | position 2 | 1.03782 | mm | 0.00415 | printed | various data of the example in text.md |
| m_1 | magnification | position 1 | -0.042738 |  | 0.00021 | printed | various data of the example in text.md |
| m_2 | magnification | position 2 | -0.221516 |  | 0.0011 | printed | various data of the example in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Real rays from object points up to 65 degrees off the axis meet within 1.3 micrometers in the far
  setting and 7.3 in the near one.
- Field: the patent prints an image height of 1.14 mm and no field angle.
- The table was read by an AI from the text of the patent and traced before it was taken.
