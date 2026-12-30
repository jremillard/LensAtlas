# Endoscope objective that looks backwards, 7 elements, 0.3 mm

- lens: US8331041B2/example-5
- source: US8331041B2
- example: Example 5, in text.md
- type: endoscope objective
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.3
- f_number: not given
- half_field_deg: 110
- wavelength_um: 0.5876
- reading: AI

## Description

An objective for the tip of an endoscope by Olympus from the patent "Imaging optical system and
image-acquisition apparatus". It sees 220 degrees across. It has 7 elements and images onto a sensor
of 0.47 mm half height.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 5.
- F-number: not given in the text. No expected value depends on it. Use F/4 for drawings.
- Half field: 110 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.799 | 0.25 | 2.17000 / 33.00 | element 1 |
| 2 | 0.63 | 0.28 | air |  |
| 3 | 2.965 | 0.25 | 2.00330 / 28.27 | element 2 |
| 4 | 0.364 | 0.49 | air |  |
| 5 | infinity | 0.42 | air | stop |
| 6 | -2 | 0.5 | 1.88300 / 40.76 | element 3 |
| 7 | -1.119 | 0.03 | air |  |
| 8 | infinity | 0.6 | 1.53172 / 48.84 | element 4 |
| 9 | -1.477 | 0.03 | air |  |
| 10 | infinity | 0.6 | 1.51965 / 75.01 | filter |
| 11 | infinity | 0.03 | air |  |
| 12 | 1.847 | 1 | 1.72916 / 54.68 | element 6 |
| 13 | -1.07 | 0.2 | 1.92286 / 18.90 | element 7 |
| 14 | 1.384 | 0.6 | 1.88300 / 40.76 | element 8 |
| 15 | infinity | 0.2 | air |  |
| 16 | infinity | 0.5 | 1.51633 / 64.14 | cover glass |
| 17 | infinity | 0.01 | 1.51000 / 63.01 | cement |
| 18 | infinity | 0.5 | 1.51633 / 64.14 | cover glass |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.3 | mm | 0.005 | printed | lens table of Example 5 in text.md |
| bf | paraxial focus from the last surface of the table |  | 0.5 | mm | 0.04 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Object distance and F-number are not printed. For an object at infinity the image falls within
  0.03 mm of the printed plane; for an object 5 mm in front of the lens it falls right on it.
- The half field is larger than 90 degrees: the lens looks a little backwards.
- The table was read by an AI from the text of the patent and traced before it was taken.
