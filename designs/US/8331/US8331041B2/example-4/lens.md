# Endoscope objective that looks backwards, 7 elements, 0.57 mm

- lens: US8331041B2/example-4
- source: US8331041B2
- example: Example 4, in text.md
- type: endoscope objective
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.57
- f_number: not given
- half_field_deg: 116.5
- wavelength_um: 0.5876
- reading: AI

## Description

An objective for the tip of an endoscope by Olympus from the patent "Imaging optical system and
image-acquisition apparatus". It sees 233 degrees across. It has 7 elements and images onto a sensor
of 0.91 mm half height.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 5.
- F-number: not given in the text. No expected value depends on it. Use F/4 for drawings.
- Half field: 116.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.626 | 0.5 | 2.17000 / 33.00 | element 1 |
| 2 | 1.25 | 0.6 | air |  |
| 3 | 6.99 | 0.35 | 1.77250 / 49.60 | element 2 |
| 4 | 0.65 | 0.95 | air |  |
| 5 | infinity | 0.2 | air | stop |
| 6 | infinity | 1.07 | 1.48749 / 70.23 | element 3 |
| 7 | -2.24 | 0.03 | air |  |
| 8 | infinity | 0.7 | 1.48749 / 70.23 | element 4 |
| 9 | -2.051 | 0.03 | air |  |
| 10 | infinity | 0.64 | 1.48749 / 70.23 | element 5 |
| 11 | -3.403 | 0.03 | air |  |
| 12 | infinity | 0.3 | 1.51800 / 75.01 | filter |
| 13 | infinity | 0.04 | air |  |
| 14 | 2.898 | 1.6 | 1.72916 / 54.68 | element 7 |
| 15 | -1.3 | 0.35 | 1.92286 / 18.90 | element 8 |
| 16 | 8 | 0.57 | air |  |
| 17 | infinity | 0.03 | air |  |
| 18 | infinity | 0.75 | 1.51633 / 64.14 | cover glass |
| 19 | infinity | 0.01 | 1.51000 / 63.01 | cement |
| 20 | infinity | 0.4 | 1.61061 / 50.20 | cover glass |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.57 | mm | 0.005 | printed | lens table of Example 4 in text.md |
| bf | paraxial focus from the last surface of the table |  | 0.4 | mm | 0.04 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Object distance and F-number are not printed. For an object at infinity the image falls within
  0.03 mm of the printed plane.
- The half field is larger than 90 degrees: the lens looks a little backwards.
- The table was read by an AI from the text of the patent and traced before it was taken.
