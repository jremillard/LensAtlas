# Camera lens, 4 elements, 5.11 mm, f/2.86

- lens: US6043941A/table-1
- source: US6043941A
- example: Embodiment 1 (Table 1) in text.md
- type: camera lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.11
- f_number: 2.86
- half_field_deg: 32.9
- wavelength_um: 0.5461
- reading: AI

## Description

A camera lens by Fuji Photo Optical Co., Ltd. from the patent "Image-forming lens having four lens
elements". It has 4 elements with spherical surfaces only. The focal length is 5.11 mm at f/2.86,
with a half field of 32.9 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 546.1 nm.

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 32.9 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 11.435 | 0.9 | 1.59142 / 61 | element 1 |
| 2 | 3.58 | 1.5 | air |  |
| 3 | 40.818 | 3 | 1.83929 / 37.1 | element 2 |
| 4 | -11.551 | 2.7 | air |  |
| 5 | infinity | 1.8 | air | stop |
| 6 | 16.652 | 2.8 | 1.83962 / 42.7 | element 3 |
| 7 | -4.436 | 0.3 | air |  |
| 8 | -3.446 | 0.8 | 1.85504 / 23.6 | element 4 |
| 9 | -5.153 | 4 | air |  |
| 10 | infinity | 2.1 | 1.51872 / 64 | cover glass or filter |
| 11 | infinity | -0.09566078 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.11 | mm | 0.025 | printed | Embodiment 1 (Table 1) in text.md |
| bf_lens | paraxial focus from surface 9, plate counted as thickness / index |  | 5.33 | mm | 0.052 | printed | Table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints thicknesses with one decimal only. That is why the focal length and the back
  focal length follow within about 1 % and not better.
- The printed back focal length of 5.33 mm counts from the last lens surface (9), with the plane
  plate as thickness divided by index.
- Check with real rays: at the printed F-number all light from the middle of the picture meets
  within 0.00024 mm of the axis, after refocusing.
- The table was read by an AI from the text of the patent and traced before it was taken.
