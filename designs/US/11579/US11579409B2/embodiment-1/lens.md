# Infrared lens for driver monitoring with a glass front lens and two plastic lenses, 3 elements, 3.6 mm, f/1.99

- lens: US11579409B2/embodiment-1
- source: US11579409B2
- example: Embodiment 1, in text.md
- type: camera lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.6
- f_number: 1.99
- half_field_deg: 33.15
- wavelength_um: 0.94
- reading: AI

## Description

An infrared lens for driver monitoring with a glass front lens and two plastic lenses from the
patent "Infrared optical imaging lens, camera module and driver monitor system" by JIANGXI
LIANCHUANG ELECTRONIC CO., LTD.. It has 3 lens elements. A camera with this lens watches the driver
of a car in near infrared light, which people cannot see.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the working wavelength near 940 nm, see the notes. The printed index and
  Abbe number, which are for visible light, are in the remarks.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 33.15 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.16 | air | stop |
| 2 | 2.131 | 0.93 | 1.7151 | glass, printed 1.73/54.7 |
| 3 | 5.982 | 0.95 | air |  |
| 4 | -1.907 | 0.91 | 1.6131 | plastic, printed 1.64/23.5, asphere |
| 5 | -0.969 | 0.07 | air | asphere |
| 6 | 3.596 | 0.5 | 1.6131 | plastic, printed 1.64/23.5, asphere |
| 7 | 1.073 | 0.3 | air | asphere |
| 8 | infinity | 0.3 | 1.5080 | filter, printed 1.52/64.2, plane-parallel plate |
| 9 | infinity | 0.48 | air |  |
| 10 | infinity | 0.4 | 1.5080 | cover glass, printed 1.52/64.2, plane-parallel plate |
| 11 | infinity | 0.125 | air |  |

Materials are indices at the working wavelength.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 4 | -7.705 | -1.39E-01 | -9.6E-02 | 9.3E-02 | 4.3E-02 | -3.1E-02 |
| 5 | -4.581 | -2.57E-01 | 2.45E-01 | -2.06E-01 | 1.07E-01 | -1.8E-02 |
| 6 | -1.164 | -1.84E-01 | 1.04E-01 | -3E-02 | 3.8E-03 | -1.33E-04 |
| 7 | -6.765 | -9.6E-02 | 3.9E-02 | -9.72E-03 | 1.1E-03 | -5.51E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.6 | mm | 0.0144 | printed | Table 1 and table 9 in text.md |

## Printed but not compared

- The aberration curves are in the drawings, which were not looked at.

## Notes

- Index: the printed indices are for visible light (d line, 587.6 nm). With them the focal length is
  1.6 to 3.3 % shorter than printed. The indices here are calculated from table 9: the first one
  from the printed power of the first lens (phi1/phi), the other from the printed sum of the powers
  of the second and third lens ((phi2 + phi3)/phi). With them the focal length agrees and the image
  falls within 0.03 mm of the printed plane. The filter and the cover glass are taken as 1.508.
- Wavelength: the drawings of the aberrations are for 920, 940 and 960 nm, so 940 nm is taken here.
- Stop: it stands 0.16 mm behind the vertex of the front surface, so its distance is printed
  negative.
- The table was read by an AI from the text of the patent and traced before it was taken.
