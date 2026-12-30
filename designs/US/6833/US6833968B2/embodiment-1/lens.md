# Camera lens, 2 elements, 3.296 mm, f/2.8

- lens: US6833968B2/embodiment-1
- source: US6833968B2
- example: Embodiment 1, table 1 in text.md
- type: camera lens
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.296
- f_number: 2.8
- half_field_deg: 36
- wavelength_um: 0.5876
- reading: AI

## Description

A small camera lens by Milestone for phones and computers, from the patent "Image pickup lens". The
stop stands in front. Behind it follow a plastic lens that is hollow towards the object, a second
diaphragm against stray light, a weak plastic lens and the cover glass of the sensor.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 36 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.13 | air | stop |
| 2 | -15.3122 | 1.6 | 1.53 / 56 | element 1, asphere |
| 3 | -1.5519 | 0 | air | asphere |
| 4 | infinity | 0.05 | air |  |
| 5 | infinity | 0.25 | air |  |
| 6 | 3.524 | 0.8 | 1.53 / 56 | element 2, asphere |
| 7 | 2.3577 | 0.8 | air | asphere |
| 8 | infinity | 1.05 | 1.52 | cover glass |
| 9 | infinity | 0.8145 | air | to the image |

Materials are the refractive index / Abbe number, where printed.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 308.8 | -2.737E-02 | 1.308E-01 | -6.038E-01 | 5.411E-01 |
| 3 | 0.174 | 2.747E-02 | -4.643E-02 | 6.315E-02 | -2.187E-02 |
| 6 | 1.183 | -2.305E-02 | 9.359E-03 | -1.24E-03 | -9.924E-05 |
| 7 | 0.235 | 1.247E-02 | -3.995E-02 | 2.641E-02 | -5.894E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.296 | mm | 0.0132 | printed | Embodiment 1, table 1 in text.md |
| bf | paraxial focus from the last surface |  | 0.8145 | mm | 0.019776 | printed | Embodiment 1, table 1 in text.md |
| f_L1 | focal length of lens 1 |  | 3.13 | mm | 0.0125 | printed | description of embodiment 1 in text.md |
| f_L2 | focal length of lens 2 |  | -17.63 | mm | 0.0705 | printed | description of embodiment 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text says that the picture height of 2.3 mm corresponds to a half field of 36 degrees.
- The text of the table prints each radius one line too high: the stop has the radius of the first
  lens face, and the last flat face of the lens has none. Moved down by one line, the radii fit the
  drawing (two bent lenses, a second diaphragm between them) and give the printed focal length and
  image distance to the last digit.
- The second diaphragm is a thin plate, surfaces 4 and 5. It only stops stray light.
- The conic constant of surface 3 is printed 1.740e0. All other numbers of the table begin with
  "0.", so it is read as 0.1740. With it the light on the axis meets seven times as well.
- The table was read by an AI from the text of the patent and traced before it was taken.
