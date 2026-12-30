# Folded night vision objective, 40 degrees, F/1.36

- lens: US6577454B2/table-1
- source: US6577454B2
- example: Table 1
- type: infrared lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 26.0
- f_number: 1.3607
- half_field_deg: 20
- wavelength_um: 0.8
- reading: AI

## Description

A fast objective for night vision goggles, bent by 90 degrees with a glass prism so that it takes
less room in front of the eyes. It works in the deep red and near infrared, 0.6 to 0.9 µm. The image
lies behind the glass window of the image intensifier tube. From the US Army.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 800 nm.

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter 19.1073.
- Half field: 20 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 23.50276 | 3.2 | 1.867922 | S-LAH58 (Ohara) |
| 2 | infinity | 2.4 | air |  |
| 3 | -72.543 | 1.8 | 1.690253 | SF64A |
| 4 | 15.265 | 2.555 | air |  |
| 5 | infinity | 1 | air | stop |
| 6 | infinity | 10 | 1.510776 | prism, BK7 |
| 7 | infinity | 10 | 1.510776 | prism, after the mirror face |
| 8 | infinity | 1 | air |  |
| 9 | 28.7 | 2 | 1.521206 | R-64 |
| 10 | 30.88 | 4 | 1.867922 | S-LAH58 (Ohara) |
| 11 | -69 | 0.1 | air |  |
| 12 | 40.212 | 7.5 | 1.612860 | SK16 |
| 13 | -20 | 2 | 1.785057 | S-NPH1 (Ohara) |
| 14 | 57.8 | 1 | air |  |
| 15 | 57.8 | 6 | 1.867922 | S-LAH58 (Ohara) |
| 16 | -57.8 | 6.172842 | air |  |
| 17 | -15.35 | 2 | 1.785057 | S-NPH1 (Ohara) |
| 18 | -75.44608 | 1.522691 | air |  |
| 19 | infinity | 3.81 | 1.480236 | window of the image tube, glass 7056 |
| 20 | infinity | 0.025394 | air |  |

Materials are the index alone. The glass names are in the remarks.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 26 | mm | 0.104 | printed | Table 5 |
| bf | back focal length |  | 0.0502 | mm | 0.001 | printed | Table 5 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The mirror inside the prism only folds the path. It is left out here: all distances and radii
  behind it have the opposite sign to the patent.
- The patent prints indexes for seven wavelengths and does not say which is the main one. At 800 nm
  the focal length (26.000) and the back focal length (0.0502) come out exactly.
- The table was read by an AI from the text of the patent and traced before it was taken.
