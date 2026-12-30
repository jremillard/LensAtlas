# Camera lens, 4 elements, 6.2 mm, f/2.79

- lens: US6043941A/table-3
- source: US6043941A
- example: Embodiment 3 (Table 3) in text.md
- type: camera lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.2
- f_number: 2.79
- half_field_deg: 29.3
- wavelength_um: 0.5461
- reading: AI

## Description

A camera lens by Fuji Photo Optical Co., Ltd. from the patent "Image-forming lens having four lens
elements". It has 4 elements with spherical surfaces only. The focal length is 6.2 mm at f/2.79,
with a half field of 29.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 546.1 nm.

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 29.3 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5.99 | 0.9 | 1.46618 / 65.6 | element 1 |
| 2 | 3.446 | 3.1 | air |  |
| 3 | -147.981 | 1.5 | 1.85504 / 23.6 | element 2 |
| 4 | -118.336 | 3 | air |  |
| 5 | infinity | 1.3 | air | stop |
| 6 | 24.438 | 2 | 1.80831 / 46.3 | element 3 |
| 7 | -3.904 | 0.1 | air |  |
| 8 | -3.566 | 0.6 | 1.85504 / 23.6 | element 4 |
| 9 | -5.684 | 0 | air |  |
| 10 | infinity | 4.2 | 1.51825 / 63.8 | cover glass or filter |
| 11 | infinity | 5.602393 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.2 | mm | 0.042 | printed | Embodiment 3 (Table 3) in text.md |
| bf_lens | paraxial focus from surface 9, plate counted as thickness / index |  | 8.45 | mm | 0.098 | printed | Table 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints thicknesses with one decimal only. That is why the focal length and the back
  focal length follow within about 1 % and not better.
- The printed back focal length of 8.45 mm counts from the last lens surface (9), with the plane
  plate as thickness divided by index.
- Check with real rays: at the printed F-number all light from the middle of the picture meets
  within 0.011 mm of the axis, after refocusing.
- The table was read by an AI from the text of the patent and traced before it was taken.
