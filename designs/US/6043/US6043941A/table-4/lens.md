# Camera lens, 4 elements, 5.81 mm, f/2.81

- lens: US6043941A/table-4
- source: US6043941A
- example: Embodiment 4 (Table 4) in text.md
- type: camera lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.81
- f_number: 2.81
- half_field_deg: 30.8
- wavelength_um: 0.5461
- reading: AI

## Description

A camera lens by Fuji Photo Optical Co., Ltd. from the patent "Image-forming lens having four lens
elements". It has 4 elements with spherical surfaces only. The focal length is 5.81 mm at f/2.81,
with a half field of 30.8 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 546.1 nm.

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 30.8 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14.71 | 1.9 | 1.51825 / 63.8 | element 1 |
| 2 | 3.466 | 4 | air |  |
| 3 | infinity | 3 | 1.92764 / 21.3 | element 2 |
| 4 | -15.678 | 0.8 | air |  |
| 5 | infinity | 2 | air | stop |
| 6 | 22.077 | 3 | 1.73234 / 54.4 | element 3 |
| 7 | -4.134 | 0.3 | air |  |
| 8 | -3.606 | 0.6 | 1.92764 / 21.3 | element 4 |
| 9 | -5.756 | 0 | air |  |
| 10 | infinity | 4.2 | 1.51825 / 63.8 | cover glass or filter |
| 11 | infinity | 5.644411 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.81 | mm | 0.061 | printed | Embodiment 4 (Table 4) in text.md |
| bf_lens | paraxial focus from surface 9, plate counted as thickness / index |  | 8.52 | mm | 0.13 | printed | Table 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints thicknesses with one decimal only. That is why the focal length and the back
  focal length follow within about 1 % and not better.
- The printed back focal length of 8.52 mm counts from the last lens surface (9), with the plane
  plate as thickness divided by index.
- Check with real rays: at the printed F-number all light from the middle of the picture meets
  within 0.014 mm of the axis, after refocusing.
- The table was read by an AI from the text of the patent and traced before it was taken.
