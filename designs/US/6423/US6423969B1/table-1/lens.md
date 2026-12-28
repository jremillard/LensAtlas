# Infrared lens, 7 elements, 190.5 mm, f/2

- lens: US6423969B1/table-1
- source: US6423969B1
- example: table 1 of the patent
- type: infrared lens
- elements: 7
- surfaces: sphere, even asphere
- materials: infrared materials
- configurations: 1
- object: infinity
- focal_length_mm: 190.5
- f_number: 2
- half_field_deg: 2.8
- wavelength_um: 10, 9, 11
- reading: AI

## Description

A lens that forms images from 3 to 5 um and from 8 to 12 um at the same time, with a cold stop, from
the patent "Dual infrared band objective lens".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z.
- Conic and asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and
  r is the distance from the axis. K = 0 is a sphere.

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter 95.25.
- Fields, field angle in deg, in y: 0, 1.96, 2.8.
- Wavelengths: 10, 9, 11 um. The main one is 10 um.
- Image: surface 16, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 185.0898 | 8.382 | ZNS_BROAD |  |
| 2 | even asphere | 117.872256 | 1.662176 | air | asphere |
| 3 | sphere | 130.6576 | 24.892 | ZNSE |  |
| 4 | sphere | -854.9132 | 1.288796 | air |  |
| 5 | sphere | -540.385 | 7.112 | GAAS |  |
| 6 | sphere | 854.9132 | 108.458 | air |  |
| 7 | sphere | 540.385 | 7.62 | ZNS_BROAD |  |
| 8 | even asphere | 179.2478 | 5.588 | air | asphere |
| 9 | sphere | 130.6576 | 13.335 | ZNSE |  |
| 10 | sphere | infinity | 5.5118 | air |  |
| 11 | sphere | 55.9562 | 5.715 | GAAS |  |
| 12 | sphere | 48.4886 | 25.832562 | air |  |
| 13 | sphere | infinity | 2.032 | ZNSE |  |
| 14 | sphere | infinity | 2.54 | air |  |
| 15 | sphere | infinity | 63.5 | air | stop |
| 16 | sphere | infinity |  |  | image |

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | -1.547745221474695E-08 | -1.5075369454960829E-12 | -1.160279912206889E-16 | -1.5259874964288014E-20 |
| 8 | 0 | 6.014024232772876E-08 | 3.1706127414934025E-12 | 1.085911922938822E-15 | -6.577344638210474E-19 |

| material | 10 um | 9 um | 11 um |
|---|---|---|---|
| ZNS_BROAD | 2.200833 | 2.212892 | 2.186965 |
| ZNSE | 2.406485 | 2.412209 | 2.400068 |
| GAAS | 3.277944 | 3.282937 | 3.272502 |

Refractive index at each wavelength, as printed in the patent.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length, rounded |  | 190.5 | mm | 0.762 | printed | text, 7.5 inches |
| f_table | focal length | 10 um | 190.274 | mm | 0.761 | printed | table, 7.4911 inches |
| bf | paraxial back focus, from surface 15 | 10 um | 63.5 | mm | 0.254 | printed | table, 2.5000 inches |
| ih | paraxial image height, f tan(angle) | 2.8 deg | 9.3015 | mm | 0.186 | printed | table, 0.3662 inches |
| fno | focal length over entrance pupil diameter |  | 2 |  | 0.008 | printed | text |

## Printed but not compared

- Other numbers and plots: see the source.

## Notes

- Converted from inches.
- The numbers were typed in by an AI from the patent's tables and checked by tracing rays.
- The patent numbers its surfaces from a dummy surface, so its surface 2 is surface 1 here.
- The field of view is 4 x 4 degrees. The 2.8 degrees that the table prints are half of its
  diagonal.
- The patent says that the printed indices are for 8 to 12 um. Its table of wavelengths says 10, 9
  and 11 um, and the usual indices of the three materials fit those.
- A second AI compared the numbers with the source and corrected: wavelengths 9 and 11 um, not 8 and
  12; half field 2.8 deg, not 2; added the focal length, back focus and image height of the table.
