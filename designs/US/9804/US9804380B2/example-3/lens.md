# Endoscope objective for use in water, 6 elements, 0.525 mm, f/4.761

- lens: US9804380B2/example-3
- source: US9804380B2
- example: Example 3, in text.md
- type: endoscope objective
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 0.525
- f_number: 4.761
- half_field_deg: 69.05
- wavelength_um: 0.5876
- reading: AI

## Description

An endoscope objective for use in water by Olympus from the patent "Endoscope objective optical
system". It has 6 elements with spherical surfaces only. The focal length is 0.525 mm at f/4.761,
with a half field of 69.05 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 8.5 from surface 1, in a medium 1.333.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 69.05 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.25 | 1.7682 / 71.79 |  |
| 2 | 0.639 | 0.41 | air |  |
| 3 | -1.354 | 0.3 | 2.0033 / 28.27 |  |
| 4 | infinity | 0.25 | air |  |
| 5 | infinity | 0.06 | air | stop |
| 6 | infinity | 0.72 | 1.58144 / 40.75 |  |
| 7 | -0.874 | 0.08 | air |  |
| 8 | infinity | 0.3 | 1.521 / 65.13 | plane plate |
| 9 | infinity | 0.03 | air |  |
| 10 | infinity | 0.49 | 1.7725 / 49.60 |  |
| 11 | -1.869 | 0.05 | air |  |
| 12 | 2.256 | 0.71 | 1.58913 / 61.14 |  |
| 13 | -1.345 | 0.3 | 1.95906 / 17.47 |  |
| 14 | -22.3 | 0.42 | air |  |
| 15 | infinity | 1.05 | 1.51633 / 64.14 | plane plate |

Materials are index / Abbe number. Water in front of the lens has the index 1.333; the patent does
not print it.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.525 | mm | 0.0021 | printed | lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The last surfaces are the cover glasses of the camera chip. The image lies on the back of the last
  glass, so the last thickness is glass and not air.
- The object distance, the image height and the field are for observation in water (the system is
  made for urology). The focal length is for air on both sides.
- The patent prints an image height of 0.652 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
