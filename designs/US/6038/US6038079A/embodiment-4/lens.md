# Sapphire endoscope objective, 0.81 mm, f/2.5, curved image

- lens: US6038079A/embodiment-4
- source: US6038079A
- example: Embodiment 4, table 4 in text.md
- type: endoscope objective
- elements: 2
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 0.8075
- f_number: 2.5
- half_field_deg: 38.5
- wavelength_um: 0.5876
- reading: AI

## Description

A tiny objective for an endoscope by Imagyn Medical Technologies, from the patent "Sapphire
objective system". All its parts are made of sapphire. Sapphire bends light strongly but spreads the
colors little, so a few simple lenses without other glasses are enough, and it resists scratches and
heat. The object is 20 mm away. A flat window stands in front. The picture lies on a sphere.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 20 from surface 1.
- Stop: surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 38.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.61 | 1.768 / 72.2 | window of sapphire |
| 2 | infinity | 0 | air |  |
| 3 | infinity | 0.1 | air | dummy surface |
| 4 | infinity | 0.04782 | air | stop |
| 5 | 2.869 | 0.7 | 1.768 / 72.2 | sapphire, element 1 |
| 6 | -0.9341 | 0.1992 | air |  |
| 7 | 2.242 | 0.9972 | 1.768 / 72.2 | sapphire, element 2 |
| 8 | -1.735 | 0 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.8075 | mm | 0.00323 | printed | Embodiment 4, table 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The index 1.768 of sapphire at the d line is in the text. The Abbe number 72.2 is the usual one of
  sapphire; the text only says 65 or more.
- The stop diameters and the diameters of the faces are in the table of the patent; see text.md.
- The picture lies on the back face of the last lens. So the last thickness is zero.
- The table was read by an AI from the text of the patent and traced before it was taken.
