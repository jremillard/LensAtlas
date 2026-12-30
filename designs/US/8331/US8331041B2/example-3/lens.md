# Endoscope objective that looks backwards, 7 elements, 0.57 mm

- lens: US8331041B2/example-3
- source: US8331041B2
- example: Example 3, in text.md
- type: endoscope objective
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.57
- f_number: not given
- half_field_deg: 116.7
- wavelength_um: 0.5876
- reading: AI

## Description

An objective for the tip of an endoscope by Olympus from the patent "Imaging optical system and
image-acquisition apparatus". It sees 233.4 degrees across. It has 7 elements and images onto a
sensor of 0.91 mm half height.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 6.
- F-number: not given in the text. No expected value depends on it. Use F/4 for drawings.
- Half field: 116.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4.079 | 0.5 | 1.88300 / 40.76 | element 1 |
| 2 | 1.425 | 0.66 | air |  |
| 3 | 6.765 | 0.36 | 1.81600 / 46.62 | element 2 |
| 4 | 0.729 | 1.19 | air |  |
| 5 | infinity | 0.03 | air |  |
| 6 | infinity | 0.37 | air | stop |
| 7 | infinity | 1.32 | 1.88300 / 40.76 | element 3 |
| 8 | -2.28 | 0.04 | air |  |
| 9 | infinity | 0.62 | 1.77250 / 49.60 | element 4 |
| 10 | -2.211 | 0.32 | 1.84666 / 23.78 | element 5 |
| 11 | -3.127 | 0.04 | air |  |
| 12 | infinity | 0.3 | 1.51800 / 75.01 | filter |
| 13 | infinity | 0.04 | air |  |
| 14 | 3.968 | 1.33 | 1.77250 / 49.60 | element 7 |
| 15 | -1.273 | 0.28 | 1.92286 / 18.90 | element 8 |
| 16 | 10.721 | 0.57 | air |  |
| 17 | infinity | 0.03 | air |  |
| 18 | infinity | 0.75 | 1.51633 / 64.14 | cover glass |
| 19 | infinity | 0.01 | 1.51000 / 63.01 | cement |
| 20 | infinity | 0.4 | 1.61061 / 50.20 | cover glass |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.57 | mm | 0.005 | printed | lens table of Example 3 in text.md |
| bf | paraxial focus from the last surface of the table |  | 0.4 | mm | 0.04 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Object distance and F-number are not printed. For an object at infinity the image falls within
  0.03 mm of the printed plane.
- The half field is larger than 90 degrees: the lens looks a little backwards.
- The table was read by an AI from the text of the patent and traced before it was taken.
