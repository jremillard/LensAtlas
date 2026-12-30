# Camera lens, 7 elements, 100 mm, f/2.8

- lens: US4705364A/table-2
- source: US4705364A
- example: TABLE 2 in text.md
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 2.8
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Nippon Kogaku K. K. from the patent "Wide angle lens". It has 7 elements with
spherical surfaces only. The focal length is 100 mm at f/2.8.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 740.17 | 25 | 1.5168 / 64.1 | element 1 |
| 2 | 112.495 | 50 | air |  |
| 3 | 113.225 | 8.5 | 1.84042 / 43.3 | element 2 |
| 4 | 75.65 | 70 | air |  |
| 5 | 77.59 | 60 | 1.7481 / 52.3 | element 3 |
| 6 | -112.495 | 10 | 1.78472 / 25.8 | element 4 |
| 7 | -574.595 | 5 | air |  |
| 8 | infinity | 15 | air | stop |
| 9 | -39.72 | 10 | 1.72825 / 28.3 | element 5 |
| 10 | -45.05 | 2.5 | air |  |
| 11 | -1528.5 | 11.5 | 1.62041 / 60.3 | element 6 |
| 12 | -92.29 | 10 | air |  |
| 13 | -47.83 | 7.5 | 1.80518 / 25.4 | element 7 |
| 14 | -73.456 | 100.847 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | TABLE 2 in text.md |
| bf | paraxial focus from the last surface |  | 100.847 | mm | 0.6 | printed | TABLE 2 in text.md |
| f_front | focal length of surfaces 1 to 4 |  | -125.79 | mm | 0.003 | printed | phi_12 of TABLE 2 in text.md |
| f_L2 | focal length of surfaces 3 and 4 |  | -302.11 | mm | 0.004 | printed | phi_2 of TABLE 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The radius of surface 1 is printed as 263.78 in the description and in the claim. It cannot be
  right: the focal length is then 107.0 instead of 100, and the power of the first two lenses
  together does not fit. The value 740.17 is calculated. With this one number the focal length
  (100.009), the image distance (100.831, printed 100.847) and the power of the first two lenses
  (-0.00794, printed -0.00795) all fit. In both embodiments the printed radius is about 2.8 times
  too small.
- The stop is a row of its own here, so the later surfaces count one higher than in the patent.
- The table was read by an AI from the text of the patent and traced before it was taken.
