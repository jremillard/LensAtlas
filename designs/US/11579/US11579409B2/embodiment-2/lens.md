# Infrared lens for driver monitoring with a glass front lens and two plastic lenses, 3 elements, 3.54 mm, f/2.01

- lens: US11579409B2/embodiment-2
- source: US11579409B2
- example: Embodiment 2, in text.md
- type: camera lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.54
- f_number: 2.01
- half_field_deg: 33.3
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
- Half field: 33.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.15 | air | stop |
| 2 | 2.304 | 1.2 | 1.7158 | glass, printed 1.73/54.7 |
| 3 | 6.706 | 0.77 | air |  |
| 4 | -1.774 | 0.85 | 1.5354 | plastic, printed 1.54/56.0, asphere |
| 5 | -1.069 | 0.14 | air | asphere |
| 6 | 2.044 | 0.5 | 1.5354 | plastic, printed 1.54/56.0, asphere |
| 7 | 1.05 | 0.5 | air | asphere |
| 8 | infinity | 0.3 | 1.5080 | filter, printed 1.52/64.2, plane-parallel plate |
| 9 | infinity | 0.28 | air |  |
| 10 | infinity | 0.4 | 1.5080 | cover glass, printed 1.52/64.2, plane-parallel plate |
| 11 | infinity | 0.125 | air |  |

Materials are indices at the working wavelength.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 4 | -4.813 | -1.19E-01 | -7.8E-02 | 8.9E-02 | 3.7E-02 | -2.8E-02 |
| 5 | -4.472 | -2.7E-01 | 2.44E-01 | -1.97E-01 | 1.09E-01 | -2E-02 |
| 6 | -2.29 | -1.93E-01 | 1.02E-01 | -3E-02 | 3.96E-03 | -1.67E-04 |
| 7 | -4.316 | -1E-01 | 3.9E-02 | -1E-02 | 1.15E-03 | -4.92E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.54 | mm | 0.0142 | printed | Table 3 and table 9 in text.md |

## Printed but not compared

- The aberration curves are in the drawings, which were not looked at.

## Notes

- Index: the printed indices are for visible light (d line, 587.6 nm). With them the focal length is
  1.6 to 3.3 % shorter than printed. The indices here are calculated from table 9: the first one
  from the printed power of the first lens (phi1/phi), the other from the printed sum of the powers
  of the second and third lens ((phi2 + phi3)/phi). With them the focal length agrees and the image
  falls within 0.03 mm of the printed plane. The filter and the cover glass are taken as 1.508.
- Wavelength: the drawings of the aberrations are for 920, 940 and 960 nm, so 940 nm is taken here.
- Stop: it stands 0.15 mm behind the vertex of the front surface, so its distance is printed
  negative.
- The table was read by an AI from the text of the patent and traced before it was taken.
