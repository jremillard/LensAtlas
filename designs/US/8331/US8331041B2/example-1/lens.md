# Endoscope objective that looks backwards, 7 elements, 0.3 mm

- lens: US8331041B2/example-1
- source: US8331041B2
- example: Example 1, in text.md
- type: endoscope objective
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.3
- f_number: not given
- half_field_deg: 110.5
- wavelength_um: 0.5876
- reading: AI

## Description

An objective for the tip of an endoscope by Olympus from the patent "Imaging optical system and
image-acquisition apparatus". It sees 221 degrees across. It has 7 elements and images onto a sensor
of 0.47 mm half height.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 5.
- F-number: not given in the text. No expected value depends on it. Use F/4 for drawings.
- Half field: 110.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.762 | 0.25 | 2.17000 / 33.00 | element 1 |
| 2 | 0.625 | 0.29 | air |  |
| 3 | 4.745 | 0.25 | 2.00330 / 28.27 | element 2 |
| 4 | 0.427 | 0.5 | air |  |
| 5 | infinity | 0.4 | air | stop |
| 6 | -1.131 | 0.5 | 1.88300 / 40.76 | element 3 |
| 7 | -1.041 | 0.05 | air |  |
| 8 | infinity | 0.65 | 1.64769 / 33.79 | element 4 |
| 9 | -1.425 | 0.05 | air |  |
| 10 | infinity | 0.6 | 1.51800 / 75.01 | filter |
| 11 | infinity | 0.05 | air |  |
| 12 | 1.8 | 0.88 | 1.72916 / 54.68 | element 6 |
| 13 | -1.122 | 0.3 | 1.92286 / 18.90 | element 7 |
| 14 | 1.122 | 0.6 | 1.88300 / 40.76 | element 8 |
| 15 | 13.117 | 0.24 | air |  |
| 16 | infinity | 0.5 | 1.51633 / 64.14 | cover glass |
| 17 | infinity | 0.01 | 1.51000 / 63.01 | cement |
| 18 | infinity | 0.5 | 1.51633 / 64.14 | cover glass |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.3 | mm | 0.005 | printed | lens table of Example 1 in text.md |
| bf | paraxial focus from the last surface of the table |  | 0.5 | mm | 0.04 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Object distance and F-number are not printed. For an object at infinity the image falls within
  0.03 mm of the printed plane; for an object 5 mm in front of the lens it falls right on it.
- The half field is larger than 90 degrees: the lens looks a little backwards.
- Table 2 prints 0.89 for the back focus and 6.26 for the total length. The lens table gives 0.906
  and 6.276.
- The table was read by an AI from the text of the patent and traced before it was taken.
