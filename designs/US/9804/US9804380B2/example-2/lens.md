# Endoscope objective for use in water, 6 elements, 0.584 mm, f/3.78

- lens: US9804380B2/example-2
- source: US9804380B2
- example: Example 2, in text.md
- type: endoscope objective
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 0.584
- f_number: 3.78
- half_field_deg: 68.9
- wavelength_um: 0.5876
- reading: AI

## Description

An endoscope objective for use in water by Olympus from the patent "Endoscope objective optical
system". It has 6 elements with spherical surfaces only. The focal length is 0.584 mm at f/3.78,
with a half field of 68.9 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 8.5 from surface 1, in a medium 1.333.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 68.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.25 | 1.7682 / 71.79 |  |
| 2 | 0.639 | 0.49 | air |  |
| 3 | -2.461 | 0.3 | 2.0033 / 28.27 |  |
| 4 | infinity | 0.03 | air |  |
| 5 | infinity | 0.91 | 1.58913 / 61.14 | stop |
| 6 | -0.978 | 0.08 | air |  |
| 7 | infinity | 0.3 | 1.521 / 65.13 | plane plate |
| 8 | infinity | 0.03 | air |  |
| 9 | infinity | 0.56 | 1.883 / 40.76 |  |
| 10 | -2.107 | 0.05 | air |  |
| 11 | 2.526 | 0.82 | 1.6968 / 55.53 |  |
| 12 | -1.667 | 0.3 | 1.95906 / 17.47 |  |
| 13 | infinity | 0.44 | air |  |
| 14 | infinity | 0.9 | 1.51633 / 64.14 | plane plate |

Materials are index / Abbe number. Water in front of the lens has the index 1.333; the patent does
not print it.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.584 | mm | 0.00234 | printed | lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The last surfaces are the cover glasses of the camera chip. The image lies on the back of the last
  glass, so the last thickness is glass and not air.
- The object distance, the image height and the field are for observation in water (the system is
  made for urology). The focal length is for air on both sides.
- The patent prints an image height of 0.751 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
