# Sapphire endoscope objective, 0.87 mm, f/2.5, flat image

- lens: US6038079A/embodiment-9
- source: US6038079A
- example: Embodiment 9, table 9 in text.md
- type: endoscope objective
- elements: 3
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 0.8748
- f_number: 2.5
- half_field_deg: 37.5
- wavelength_um: 0.5876
- reading: AI

## Description

A tiny objective for an endoscope by Imagyn Medical Technologies, from the patent "Sapphire
objective system". All its parts are made of sapphire. Sapphire bends light strongly but spreads the
colors little, so a few simple lenses without other glasses are enough, and it resists scratches and
heat. The object is 20 mm away. The front window is also a hollow lens, which widens the view.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 20 from surface 1.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 37.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.6 | 1.768 / 72.2 | sapphire, element 1 |
| 2 | 3.418 | 0.7 | air |  |
| 3 | infinity | 0.3119 | air | stop |
| 4 | infinity | 0.7 | 1.768 / 72.2 | sapphire, element 2 |
| 5 | -1.267 | 0.2908 | air |  |
| 6 | 1.549 | 1.79 | 1.768 / 72.2 | sapphire, the picture lies in it, element 3, to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | in the last medium (sapphire) | 0.8748 | mm | 0.0035 | printed | Embodiment 9, table 9 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The index 1.768 of sapphire at the d line is in the text. The Abbe number 72.2 is the usual one of
  sapphire; the text only says 65 or more.
- The stop diameters and the diameters of the faces are in the table of the patent; see text.md.
- The picture lies on the back face of the last sapphire piece, where a fiber bundle is cemented on.
  The printed focal length, 0.8748, is the one in sapphire: the one in air divided by 1.768.
- The table was read by an AI from the text of the patent and traced before it was taken.
