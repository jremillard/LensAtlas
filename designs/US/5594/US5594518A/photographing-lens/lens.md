# Camera lens, 3 elements, 34.477 mm, f/3.5

- lens: US5594518A/photographing-lens
- source: US5594518A
- example: Photographing lens in text.md
- type: camera lens
- elements: 3
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 34.477
- f_number: 3.5
- half_field_deg: 32.1
- wavelength_um: 0.5876
- reading: AI

## Description

A triplet by Nikon Corporation for a simple 35 mm camera, 34.5 mm at f/3.5. The stop is behind the
lens.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 32.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 10.08 | 3.3 | 1.6968 / 55.5 | element 1 |
| 2 | 14.734 | 1.171 | air |  |
| 3 | -20.732 | 1 | 1.6398 / 34.6 | element 2 |
| 4 | 11.755 | 0.474 | air |  |
| 5 | 19.201 | 2.6 | 1.8042 / 46.5 | element 3 |
| 6 | -19.201 | 1.2 | air |  |
| 7 | infinity | 28.501 | air | stop, to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 34.477 | mm | 0.138 | printed | Photographing lens in text.md |
| bf | paraxial focus from the last surface |  | 28.501 | mm | 0.12 | printed | Photographing lens in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The half field follows from the picture size of 24 x 36 mm. The patent moves this lens along a
  slanted path when it focuses, to cancel the parallax of the finder.
- The table was read by an AI from the text of the patent and traced before it was taken.
